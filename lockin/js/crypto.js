// Seal and open the Claude feed with a passphrase (AES-GCM, key from PBKDF2-SHA256).
// The same file runs in the browser and in Node 20+ (tools/seal.mjs), so the routine
// can publish marks and deadlines to a public GitHub Pages site without exposing them.
const enc = new TextEncoder(), dec = new TextDecoder();
const b64 = buf => { let s = ''; new Uint8Array(buf).forEach(b => { s += String.fromCharCode(b); }); return btoa(s); };
const unb64 = s => Uint8Array.from(atob(s), c => c.charCodeAt(0));
const ITER = 210000;

async function keyFrom(pass, salt) {
  const base = await crypto.subtle.importKey('raw', enc.encode(pass), 'PBKDF2', false, ['deriveKey']);
  return crypto.subtle.deriveKey({ name: 'PBKDF2', salt, iterations: ITER, hash: 'SHA-256' }, base, { name: 'AES-GCM', length: 256 }, false, ['encrypt', 'decrypt']);
}

export async function seal(obj, pass) {
  const salt = crypto.getRandomValues(new Uint8Array(16)), iv = crypto.getRandomValues(new Uint8Array(12));
  const key = await keyFrom(pass, salt);
  const ct = await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, key, enc.encode(JSON.stringify(obj)));
  return { lockin: 'sealed', v: 1, iter: ITER, salt: b64(salt), iv: b64(iv), data: b64(ct) };
}

export async function open(box, pass) {
  if (!box || box.lockin !== 'sealed') return box;
  const key = await keyFrom(pass, unb64(box.salt));
  try {
    const pt = await crypto.subtle.decrypt({ name: 'AES-GCM', iv: unb64(box.iv) }, key, unb64(box.data));
    return JSON.parse(dec.decode(pt));
  } catch {
    throw new Error('Wrong feed passphrase');
  }
}
