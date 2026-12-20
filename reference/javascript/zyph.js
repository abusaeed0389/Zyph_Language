/*!
 * Zyph Language - JavaScript reference implementation (spec v1.0)
 * (c) Abu Saeed - https://isaeedx.vercel.app - MIT License
 *
 * Works in browsers, Android WebView and Node.js. No dependencies.
 * The block between ZYPH-CORE-BEGIN and ZYPH-CORE-END is copied into
 * ui/index.html by tools/sync_core.py. Edit it here, then run the tool.
 */
/*ZYPH-CORE-BEGIN*/
var Zyph = (function () {
  'use strict';

  var VERSION = '1.0';
  var SPACE_CODE = '34';
  var MAP = {
    A: '00', B: '22', C: '44', D: '66', E: '88', F: '12', G: '14', H: '16',
    I: '18', J: '23', K: '25', L: '27', M: '29', N: '32', O: '28', P: '26',
    Q: '24', R: '19', S: '17', T: '15', U: '13', V: '99', W: '77', X: '55',
    Y: '33', Z: '11'
  };
  var REV = {};
  Object.keys(MAP).forEach(function (k) { REV[MAP[k]] = k; });

  // Whitespace set, identical in every Zyph implementation (spec section 4.1).
  var WS = '\\t\\v\\f \\u00a0\\u1680\\u2000-\\u200a\\u2028\\u2029\\u202f\\u205f\\u3000\\ufeff';
  var WS_ONE = new RegExp('^[' + WS + ']$');
  var DECODE_RE = '\\[([\\s\\S])\\]|([0-9]{2})|([0-9])|(\\r?\\n)|([' + WS + '\\r])|([\\s\\S])';

  // Text -> tokens. Token: {t: 'l'|'x'|'br', big, small, s}
  function tokensEncode(text) {
    var out = [];
    Array.from(String(text)).forEach(function (ch) {
      if (/^[a-zA-Z]$/.test(ch)) {
        var u = ch.toUpperCase();
        out.push({ t: 'l', big: MAP[u], small: u, s: MAP[u] });
      } else if (ch === '\n') {
        out.push({ t: 'br', s: '\n' });
      } else if (ch === '\r') {
        /* dropped */
      } else if (WS_ONE.test(ch)) {
        out.push({ t: 'l', big: SPACE_CODE, small: 'space', s: SPACE_CODE });
      } else if (/^[0-9\[\]]$/.test(ch)) {
        out.push({ t: 'x', big: ch, small: '', s: '[' + ch + ']' });
      } else {
        out.push({ t: 'x', big: ch, small: '', s: ch });
      }
    });
    return out;
  }

  // Code -> tokens. mode: 'lower' | 'title' | 'upper'
  function tokensDecode(text, mode) {
    var out = [], unmatched = 0, start = true, m;
    var re = new RegExp(DECODE_RE, 'gu');
    text = String(text);
    while ((m = re.exec(text)) !== null) {
      if (m[1] !== undefined) {
        out.push({ t: 'x', big: m[1], small: '', s: m[1] });
        start = false;
      } else if (m[2] !== undefined) {
        if (m[2] === SPACE_CODE) {
          out.push({ t: 'sp', s: ' ' });
          start = true;
        } else if (REV[m[2]]) {
          var L = REV[m[2]];
          var c = mode === 'upper' ? L : (mode === 'title' && start ? L : L.toLowerCase());
          out.push({ t: 'l', big: c, small: m[2], s: c });
          start = false;
        } else {
          unmatched++;
          out.push({ t: 'bad', big: '?', small: m[2], s: '?' });
          start = false;
        }
      } else if (m[3] !== undefined) {
        unmatched++;
        out.push({ t: 'bad', big: '?', small: m[3], s: '?' });
        start = false;
      } else if (m[4] !== undefined) {
        out.push({ t: 'br', s: '\n' });
        start = true;
      } else if (m[5] !== undefined) {
        /* separator, ignored */
      } else {
        out.push({ t: 'x', big: m[6], small: '', s: m[6] });
        start = false;
      }
    }
    return { toks: out, unmatched: unmatched };
  }

  function joinEncoded(toks, compact) {
    var o = '', prev = false;
    toks.forEach(function (k) {
      if (k.t === 'br') { o += '\n'; prev = false; }
      else { o += (prev && !compact ? ' ' : '') + k.s; prev = true; }
    });
    return o;
  }

  function joinDecoded(toks) {
    return toks.map(function (k) { return k.s; }).join('');
  }

  function encode(text, opts) {
    return joinEncoded(tokensEncode(text), !!(opts && opts.compact));
  }

  function decode(code, opts) {
    var r = tokensDecode(code, (opts && opts.case) || 'lower');
    return { text: joinDecoded(r.toks), unmatched: r.unmatched };
  }

  return {
    VERSION: VERSION, SPACE_CODE: SPACE_CODE, MAP: MAP, REV: REV,
    encode: encode, decode: decode,
    tokensEncode: tokensEncode, tokensDecode: tokensDecode,
    joinEncoded: joinEncoded, joinDecoded: joinDecoded
  };
})();
/*ZYPH-CORE-END*/

if (typeof module !== 'undefined' && module.exports) { module.exports = Zyph; }
