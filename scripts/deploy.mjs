import { readFile } from 'node:fs/promises';
import { createHash } from 'node:crypto';
import { setTimeout as sleep } from 'node:timers/promises';

const worker = 'lantian-law-course';
const homepage = 'https://lantian-law-course.gu33gu.workers.dev/';
const { CLOUDFLARE_ACCOUNT_ID: account, CLOUDFLARE_API_TOKEN: token } = process.env;
if (!token || !/^[a-f0-9]{32}$/i.test(account ?? '')) {
  throw new Error('请在 GitHub Actions Secrets 中配置 CLOUDFLARE_ACCOUNT_ID 和 CLOUDFLARE_API_TOKEN。');
}
const html = await readFile('public/index.html');
const js = await readFile('worker.js');
const form = new FormData();
function part(name, data, type) {
  form.append(name, new Blob([data], { type }), name);
}
part('metadata', JSON.stringify({
  main_module: 'worker.js',
  compatibility_date: '2026-12-13',
  compatibility_flags: [],
  bindings: [],
  keep_bindings: ['plain_text', 'secret_text']
}), 'application/json');
part('worker.js', js, 'application/javascript+module');
part('public/index.html', html, 'text/plain');

const response = await fetch('https://api.cloudflare.com/client/v4/accounts/' + account + '/workers/scripts/' + worker, {
  method: 'PUT', redirect: 'error', body: form,
  headers: { Authorization: 'Bearer ' + token },
  signal: AbortSignal.timeout(60000)
});
const result = await response.json();
if (!response.ok || !result.success || result.result?.id !== worker) {
  throw new Error('Cloudflare 上传失败 HTTP ' + response.status + ' ' +
    JSON.stringify(result.errors?.map(e => e.code)));
}
console.log('Deployment', result.result.deployment_id);
const hash = bytes => createHash('sha256').update(bytes).digest('hex');
const expected = hash(html);
for (let attempt = 0; attempt < 12; attempt++) {
  try {
    const page = await fetch(homepage, { cache: 'no-store', redirect: 'error', signal: AbortSignal.timeout(10000) });
    if (page.ok && hash(Buffer.from(await page.arrayBuffer())) === expected) {
      console.log('Verified', homepage, expected);
      process.exit(0);
    }
  } catch (error) {
    console.warn('Homepage check', error.name);
  }
  await sleep(5000);
}
throw new Error('已上传，但线上首页的 SHA-256 未通过核对，请检查生产版本。');
