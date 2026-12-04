// news-image-20261204 — Friday 4 December 2026, "The World in One Day".
// A broadsheet front page for the day's world news, drawn from scratch by
// render.py with PIL: the Senate grilling of Nvidia's Huang, the strongest
// El Niño on record, India's parliament passing the women's quota and
// seat-redrawing bills, five number tiles and a twelve-story brief grid.
// The finished poster ships beside this file as entry.png.
//
// This program only moves that poster: it reads entry.png, proves it is a
// whole PNG inside the gate (no more than 1 MiB, no more than 1024x1024,
// chunk chain ending exactly on IEND), and writes the same bytes to
// /output/entry.png. The same entry.png always gives the same output
// bytes; the program never touches the network. Node 22, standard
// library only.
//
// Try it locally: first make the output folder, then run with the folder
// named in MAKEFUN_OUTPUT_DIR (the grader's container uses /output as-is
// instead).
//   mkdir -p out; MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync } from 'node:fs';
import { readFileSync } from 'node:fs';
import { writeFileSync } from 'node:fs';
import { join as joinPath } from 'node:path';

const MAX_BYTES = 1048576;
const MAX_SIDE = 1024;
const PNG_SIG = Buffer.from('89504e470d0a1a0a', 'hex');

function die(msg: string): never {
  throw new Error(`entry.png failed validation: ${msg}`);
}

// CRC-32 (IEEE) table, built once, for checking every chunk's checksum
// as the chain is walked.
const CRC_TABLE: number[] = (() => {
  const table: number[] = [];
  for (let n = 0; n < 256; n += 1) {
    let c = n;
    for (let k = 0; k < 8; k += 1) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
    table.push(c >>> 0);
  }
  return table;
})();

function crc32(b: Buffer, start: number, end: number): number {
  let c = 0xffffffff;
  for (let i = start; i < end; i += 1) {
    c = CRC_TABLE[(c ^ b[i]!) & 0xff]! ^ (c >>> 8);
  }
  return (c ^ 0xffffffff) >>> 0;
}

function u32be(b: Buffer, at: number): number {
  return b.readUInt32BE(at);
}

// Read the poster next to this program and check it is a whole PNG: the
// 8-byte signature, a 13-byte IHDR first, dimensions inside the cap, and
// a chunk chain that lands on IEND at the final byte with no trailing
// junk. Anything off fails here instead of reaching the grader.
function loadPoster(): { bytes: Buffer; width: number; height: number } {
  const poster = new URL('./entry.png', import.meta.url);
  const bytes = readFileSync(poster);
  if (bytes.length > MAX_BYTES) {
    die(`size ${bytes.length} bytes exceeds the 1 MiB cap`);
  }
  if (bytes.length <= 32) {
    die('too short to hold a header and an IEND chunk');
  }
  if (!bytes.subarray(0, 8).equals(PNG_SIG)) {
    die('missing the 8-byte PNG signature');
  }
  if (u32be(bytes, 8) !== 13 || bytes.subarray(12, 16).toString('latin1') !== 'IHDR') {
    die('first chunk is not a 13-byte IHDR');
  }
  const width = u32be(bytes, 16);
  const height = u32be(bytes, 20);
  if (width < 1 || height < 1) die('a zero dimension is not an image');
  if (width > MAX_SIDE || height > MAX_SIDE) {
    die(`dimensions ${width}x${height} exceed 1024x1024`);
  }
  let at = 8;
  for (;;) {
    if (at + 8 > bytes.length) die('chunk chain runs past the end');
    const len = u32be(bytes, at);
    const type = bytes.subarray(at + 4, at + 8).toString('latin1');
    const next = at + 12 + len;
    if (next > bytes.length) die(`chunk ${type} runs past the end`);
    if (crc32(bytes, at + 4, at + 8 + len) !== u32be(bytes, at + 8 + len)) {
      die(`chunk ${type} fails its checksum`);
    }
    if (type === 'IEND') {
      if (len !== 0) die('IEND carries data');
      if (next !== bytes.length) die('bytes trail after IEND');
      break;
    }
    at = next;
  }
  return { bytes, width, height };
}

const poster = loadPoster();
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
writeFileSync(joinPath(outDir, 'entry.png'), poster.bytes);
console.log(`copied entry.png (${poster.bytes.length} bytes, ${poster.width}x${poster.height}) to ${joinPath(outDir, 'entry.png')}`);
