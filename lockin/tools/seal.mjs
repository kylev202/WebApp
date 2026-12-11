#!/usr/bin/env node
// Seal the feed so marks and deadlines aren't readable on the public Pages site.
//   LOCKIN_PASSPHRASE=... node lockin/tools/seal.mjs lockin/data/feed.plain.json lockin/data/feed.json
// The app opens it with the passphrase saved in Settings → Claude.
import { readFileSync, writeFileSync } from 'node:fs';
import { seal } from '../js/crypto.js';

const [src, dst] = process.argv.slice(2);
const pass = process.env.LOCKIN_PASSPHRASE;
if (!src || !dst) { console.error('usage: node seal.mjs <plain.json> <out.json>'); process.exit(1); }
if (!pass || pass.length < 8) { console.error('Set LOCKIN_PASSPHRASE (8+ characters).'); process.exit(1); }
const data = JSON.parse(readFileSync(src, 'utf8'));
writeFileSync(dst, JSON.stringify(await seal(data, pass)));
console.log(`sealed ${src} -> ${dst}`);
