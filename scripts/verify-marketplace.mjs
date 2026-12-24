import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { lstat, readdir, readFile } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

export const markerName = '.soho-marketplace.json';
export const digest = (bytes) => createHash('sha256').update(bytes).digest('hex');
async function readJson(root, file) {
  const bytes = await readFile(path.join(root, file), 'utf8');
  try { return JSON.parse(bytes); } catch { throw new Error(`Invalid marketplace JSON: ${file}; content suppressed`); }
}
const catalogs = ['.agents/plugins/marketplace.json', '.claude-plugin/marketplace.json', '.cursor-plugin/marketplace.json'];
const rootFiles = [...catalogs, 'README.md', 'README.kk.md', 'README.en.md', 'AGENTS.md', '.gitignore', '.gitlab-ci.yml', 'scripts/verify-marketplace.mjs'];
const pluginFiles = ['.codex-plugin/plugin.json', 'mcp-claude.json', 'plugin.json', '.claude-plugin/plugin.json', '.cursor-plugin/plugin.json', 'mcp.json', '.mcp.json', 'README.md', 'CHANGELOG.md', 'release-metadata.json', 'scripts/distribution-lib.mjs', 'scripts/generate-mcp-config.mjs', 'scripts/version-check.mjs'];
function atLeastZeroOne(version, patch) {
  const match = /^(\d+)\.(\d+)\.(\d+)/.exec(version);
  return !!match && (Number(match[1]) > 0 || Number(match[2]) > 1 || (Number(match[2]) === 1 && Number(match[3]) >= patch));
}
export function allowedPublicPath(file) {
  if (typeof file !== 'string' || file.includes('\\') || file.split('/').some((part) => !part || part === '.' || part === '..')) return false;
  if (file === 'plugins/soho-agent/skills/soho-graphql/scripts/checkpoint.py') return true;
  if (file === 'plugins/soho-agent/skills/soho-automation-workflows/scripts/simulate_replies.py') return true;
  return rootFiles.includes(file) || pluginFiles.some((name) => file === `plugins/soho-agent/${name}`) || /^plugins\/soho-agent\/skills\/[a-z0-9-]+\/(?:[a-zA-Z0-9_.-]+\/)*[a-zA-Z0-9_.-]+\.md$/.test(file) || /^plugins\/soho-agent\/skills\/soho-learning-lessons\/scripts\/(?:compile_lessons|evaluate_quiz|upload_file|upload_video|quiz_move)\.py$/.test(file);
}

export async function publicFiles(root, { ignoreRefreshLock = false } = {}) {
  const result = [];
  let entries = 0;
  async function visit(relative = '') {
    for (const item of await readdir(path.join(root, relative), { withFileTypes: true })) {
      if (!relative && ignoreRefreshLock && item.name === '.soho-refresh-lock') {
        if (!item.isDirectory()) throw new Error('Invalid marketplace refresh lock');
        continue;
      }
      // An IDE can attach an untracked project to a local checkout. Keep standalone exports strict.
      if (!relative && item.name === '.idea' && item.isDirectory() &&
          await lstat(path.join(root, '.git')).then(stat => stat.isDirectory(), () => false)) {
        const tracked = execFileSync('git', ['-c', 'core.fsmonitor=false', 'ls-files', '--', '.idea/'], { cwd: root });
        if (tracked.length) throw new Error('Tracked IDE files in marketplace');
        continue;
      }
      if (!relative && item.name === '.git') {
        if (!item.isDirectory()) throw new Error('Marketplace .git must be a directory, not a symlink/worktree file');
        continue;
      }
      if (++entries > 2_000 || relative.split('/').length > 32) throw new Error('Marketplace traversal limit exceeded');
      const file = path.posix.join(relative, item.name);
      if (item.isSymbolicLink()) throw new Error(`Marketplace symlink is forbidden: ${file}`);
      if (item.isDirectory()) await visit(file);
      else if (item.isFile()) result.push(file);
      else throw new Error(`Unsupported marketplace component: ${file}`);
    }
  }
  await visit();
  return result.sort();
}

export async function verifyMarketplace(root, { ignoreRefreshLock = false, upgrading = false } = {}) {
  const actual = await publicFiles(root, { ignoreRefreshLock });
  const markerStat = await lstat(path.join(root, markerName));
  if (!markerStat.isFile() || markerStat.size > 256_000) throw new Error('Invalid marketplace generation marker');
  const marker = await readJson(root, markerName);
  if (marker.schemaVersion !== 1 || marker.generator !== 'soho-agent-marketplace' || marker.name !== 'soho-agent' || !Array.isArray(marker.files) || marker.files.length > 1_000) throw new Error('Not a managed SOHO marketplace');
  const expected = new Set();
  let size = 0;
  // Only an upgrade can consume the previous lesson helper paths. Check the original
  // inventory and file hashes in place before the generator moves the helpers.
  const legacyLessons = upgrading && /^0\.2\.1[2-7]$/.test(marker.packageVersion);
  for (const entry of marker.files) {
    const file = entry?.path;
    const allowedPath = legacyLessons && typeof file === 'string'
      ? file.replace(/^plugins\/soho-agent\/skills\/soho-lesson-management\/scripts\//, 'plugins/soho-agent/skills/soho-learning-lessons/scripts/')
      : file;
    if (!allowedPublicPath(allowedPath) || expected.has(entry.path) || !/^[a-f0-9]{64}$/.test(entry.sha256) || !Number.isSafeInteger(entry.bytes) || entry.bytes < 0 || entry.bytes > 2_000_000) throw new Error('Invalid marketplace file inventory');
    expected.add(entry.path);
    const stat = await lstat(path.join(root, entry.path));
    if (!stat.isFile() || stat.size !== entry.bytes || (size += stat.size) > 20_000_000) throw new Error(`Marketplace file changed: ${entry.path}`);
    if (digest(await readFile(path.join(root, entry.path))) !== entry.sha256) throw new Error(`Marketplace file changed: ${entry.path}; preserve local changes before refresh`);
  }
  expected.add(markerName);
  if (actual.length !== expected.size || actual.some((file) => !expected.has(file))) throw new Error('Marketplace contains unmanaged/missing files; preserve them before refresh');
  // Existing exports predate translated READMEs; allow their intact inventory
  // so the updater can add translations without weakening unmanaged-file checks.
  const translations = ['README.kk.md', 'README.en.md'];
  const native = expected.has('plugins/soho-agent/.codex-plugin/plugin.json');
  const requiredRootFiles = rootFiles.filter((file) => (!native || file !== '.cursor-plugin/marketplace.json') && (!translations.includes(file) || translations.some((name) => expected.has(name))));
  const requiredPluginFiles = pluginFiles.filter((file) => native ? !['plugin.json', 'mcp.json', '.cursor-plugin/plugin.json'].includes(file) : !['.codex-plugin/plugin.json', 'mcp-claude.json'].includes(file));
  if (native && ['plugin.json', 'mcp.json', '.cursor-plugin/plugin.json'].some((file) => expected.has(`plugins/soho-agent/${file}`))) throw new Error('Native marketplace must not include portable/Cursor adapters');
  for (const required of requiredRootFiles.concat(requiredPluginFiles.map((file) => `plugins/soho-agent/${file}`))) if (!expected.has(required)) throw new Error(`Marketplace missing required file: ${required}`);
  const pluginRoot = path.join(root, 'plugins/soho-agent');
  const manifest = await readJson(pluginRoot, native ? '.codex-plugin/plugin.json' : 'plugin.json');
  if (manifest.name !== marker.name || manifest.version !== marker.packageVersion) throw new Error('Marketplace package identity/version mismatch');
  for (const adapter of ['.claude-plugin/plugin.json', ...(native ? [] : ['.cursor-plugin/plugin.json']), 'release-metadata.json']) {
    const value = await readJson(pluginRoot, adapter);
    const identity = adapter === 'release-metadata.json' ? value.package : value;
    if (identity.name !== marker.name || identity.version !== marker.packageVersion) throw new Error('Marketplace adapter version mismatch');
  }
  if (native && (manifest.mcpServers !== './.mcp.json' || manifest.skills !== './skills/' || (await readJson(pluginRoot, '.claude-plugin/plugin.json')).mcpServers !== './mcp-claude.json')) throw new Error('Invalid native client configuration paths');
  for (const file of catalogs.filter((file) => !native || file !== '.cursor-plugin/marketplace.json')) {
    const value = await readJson(root, file);
    const entry = value.plugins?.[0];
    if (value.name !== marker.name || value.plugins.length !== 1 || entry.name !== marker.name || (typeof entry.source === 'string' ? entry.source : entry.source?.path) !== './plugins/soho-agent') throw new Error(`Invalid marketplace catalog: ${file}`);
  }
  const principalResource = atLeastZeroOne(marker.packageVersion, 7);
  const nativeScopes = principalResource ? ['soho.connections.manage'] : atLeastZeroOne(marker.packageVersion, 5) ? ['soho.learning.read', 'soho.learning.write'] : ['soho.learning.read'];
  for (const file of native ? ['.mcp.json', 'mcp-claude.json'] : ['mcp.json', '.mcp.json']) {
    const value = await readJson(pluginRoot, file);
    const nativeServer = file === 'mcp-claude.json'
      ? { type: 'http', url: marker.endpoint, oauth: { clientId: 'soho-agent-claude-code', callbackPort: 8766, scopes: nativeScopes.join(' ') } }
      : { type: 'http', url: marker.endpoint, tool_timeout_sec: atLeastZeroOne(marker.packageVersion, 11) ? 150 : undefined, scopes: nativeScopes, oauth_resource: marker.endpoint, oauth: { clientId: 'soho-agent-codex', callbackUrl: 'http://127.0.0.1/callback' } };
    const expectedConfig = native ? { mcpServers: { soho: nativeServer } } : { ...(file === 'mcp.json' ? { $schema: 'https://agent-plugins.org/schemas/1.0.0/mcp.schema.json' } : {}), mcpServers: { soho: { type: file === 'mcp.json' ? 'streamable-http' : 'http', url: marker.endpoint } } };
    if (JSON.stringify(value) !== JSON.stringify(expectedConfig)) throw new Error('Marketplace MCP endpoint/OAuth/credential mismatch');
  }
  if (!['https://api.soholms.com/mcp'].includes(marker.endpoint) || marker.source?.exportSha256 !== digest(JSON.stringify(marker.files))) throw new Error('Invalid marketplace endpoint/provenance');
  return marker;
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  try {
    const root = path.resolve(process.argv[2] ?? path.join(path.dirname(fileURLToPath(import.meta.url)), '..'));
    const result = await verifyMarketplace(root);
    console.log(JSON.stringify({ name: result.name, version: result.packageVersion, files: result.files.length, valid: true }));
  } catch (error) { console.error(error.message); process.exitCode = 1; }
}
