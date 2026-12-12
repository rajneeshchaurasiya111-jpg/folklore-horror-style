// Bina Remotion/Chrome ke turant PNG: SVG likhta hai, phir rsvg-convert se PNG banata hai.
// Chalao:  npx tsx scripts/preview.tsx [frame]
import React from 'react';
import {renderToStaticMarkup} from 'react-dom/server';
import {writeFileSync, mkdirSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
import {FamilyNightScene} from '../src/FamilyNightScene';

const frame = Number(process.argv[2] ?? 0);
mkdirSync('out', {recursive: true});
writeFileSync('out/scene.svg', renderToStaticMarkup(<FamilyNightScene frame={frame} />));
execFileSync('rsvg-convert', ['-w', '1280', '-h', '720', 'out/scene.svg', '-o', 'out/scene_preview.png']);
console.log('wrote out/scene.svg and out/scene_preview.png (frame', frame + ')');
