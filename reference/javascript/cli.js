#!/usr/bin/env node
'use strict';
const fs = require('fs');
const Zyph = require('./zyph.js');

const HELP = `Zyph ${Zyph.VERSION} - hidden code language

Usage:
  node cli.js encode [--compact] [text...]
  node cli.js decode [--case lower|title|upper] [code...]
  node cli.js key

With no text argument the input is read from standard input.`;

function readInput(args) {
  return args.length ? args.join(' ') : fs.readFileSync(0, 'utf8').replace(/\n$/, '');
}

function main(argv) {
  const cmd = argv[0];
  const rest = argv.slice(1);
  if (!cmd || cmd === '-h' || cmd === '--help') { console.log(HELP); return 0; }
  if (cmd === 'key') {
    Object.keys(Zyph.MAP).forEach(k => console.log(k + '=' + Zyph.MAP[k]));
    console.log('SPACE=' + Zyph.SPACE_CODE);
    return 0;
  }
  let compact = false, mode = 'lower';
  const args = [];
  for (let i = 0; i < rest.length; i++) {
    if (rest[i] === '--compact') compact = true;
    else if (rest[i] === '--case') mode = rest[++i];
    else args.push(rest[i]);
  }
  if (cmd === 'encode') { console.log(Zyph.encode(readInput(args), { compact })); return 0; }
  if (cmd === 'decode') {
    if (['lower', 'title', 'upper'].indexOf(mode) < 0) { console.error('--case must be lower, title or upper'); return 2; }
    const r = Zyph.decode(readInput(args), { case: mode });
    console.log(r.text);
    if (r.unmatched) console.error('warning: ' + r.unmatched + ' unmatched code(s) shown as ?');
    return 0;
  }
  console.error('Unknown command: ' + cmd + '\n\n' + HELP);
  return 2;
}

process.exitCode = main(process.argv.slice(2));
