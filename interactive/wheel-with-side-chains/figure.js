/* B3, chapter 8: the wheel of the genetic code. You choose the letters one by one, and the words that are still possible keep their colour. The table is that of data/B3/genetic-code. The still twin is figs/B3/b3-08-wheel-with-side-chains.py. */
chbFigure("wheel-with-side-chains", (function () {
  var W = 440, H = 262, CX = 126, CY = 130, R = 122, L = "UCAG";
  var CODE = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG";
  var BASE = { U: "#F3C9C0", C: "#C3D3F7", A: "#BFD3C6", G: "#F8E6B8" };
  var KIND = { oily: ["#F0DDCB", "#8A3D05"], polar: ["#DCE6CF", "#3F6212"], plus: ["#D2DCF7", "#1E40AF"], minus: ["#F5CFD8", "#9F1239"], none: ["#E1E3E6", "#374151"], stop: ["#D2D3D5", "#1F2937"] };
  var ONE = {
    F: ["Phe", "oily", "CH₂\u2013C₆H₅"], L: ["Leu", "oily", "CH₂\u2013CH(CH₃)₂"], I: ["Ile", "oily", "CH(CH₃)\u2013CH₂\u2013CH₃"], M: ["Met", "oily", "CH₂\u2013CH₂\u2013S\u2013CH₃"],
    V: ["Val", "oily", "CH(CH₃)₂"], A: ["Ala", "oily", "CH₃"], P: ["Pro", "oily", "CH₂\u2013CH₂\u2013CH₂\u2013(N)"], W: ["Trp", "oily", "CH₂\u2013C₈H₆N"],
    S: ["Ser", "polar", "CH₂\u2013OH"], T: ["Thr", "polar", "CH(OH)\u2013CH₃"], Y: ["Tyr", "polar", "CH₂\u2013C₆H₄\u2013OH"], C: ["Cys", "polar", "CH₂\u2013SH"],
    N: ["Asn", "polar", "CH₂\u2013CO\u2013NH₂"], Q: ["Gln", "polar", "CH₂\u2013CH₂\u2013CO\u2013NH₂"], H: ["His", "polar", "CH₂\u2013C₃H₃N₂"],
    K: ["Lys", "plus", "(CH₂)₄\u2013NH₃⁺"], R: ["Arg", "plus", "(CH₂)₃\u2013NH\u2013C(NH₂)₂⁺"], D: ["Asp", "minus", "CH₂\u2013COO⁻"], E: ["Glu", "minus", "CH₂\u2013CH₂\u2013COO⁻"],
    G: ["Gly", "none", "H"], "*": ["stop", "stop", ""] };
  function fits(k, v) {
    return (!v.first || (k >> 4) === v.first - 1) && (!v.second || ((k >> 2) & 3) === v.second - 1) && (!v.third || (k & 3) === v.third - 1);
  }
  function left(v) {
    var words = 0, names = [];
    for (var k = 0; k < 64; k++) if (fits(k, v)) { words++; if (names.indexOf(CODE[k]) < 0) names.push(CODE[k]); }
    return { words: words, names: names };
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = left(v), n = a.names.length, open = !v.first + !v.second + !v.third, say;
      if (open === 3) say = "start";
      else if (open === 0) say = a.names[0] === "*" ? "stop" : "done";
      else if (!v.third && open === 1 && n === 1) say = "enough";
      else if (!v.third && open === 1) say = "third";
      else if (v.second === 1) say = "oily";
      else say = "some";
      return { words: a.words, meanings: n, say: say };
    },
    draw: function (v, m, t) {
      var f2 = t.f2, vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', names = left(v).names;
      function at(r, a) { var q = a * Math.PI / 180; return [CX + r * Math.sin(q), CY - r * Math.cos(q)]; }
      function sector(r0, r1, a0, a1, fill, faint) {
        var a = at(r1, a0), b = at(r1, a1), c = at(r0, a1), d = at(r0, a0);
        return '<path d="M' + f2(a[0]) + " " + f2(a[1]) + "A" + r1 + " " + r1 + " 0 0 1 " + f2(b[0]) + " " + f2(b[1]) + "L" + f2(c[0]) + " " + f2(c[1]) + (r0 ? "A" + r0 + " " + r0 + " 0 0 0 " + f2(d[0]) + " " + f2(d[1]) : "") + 'Z" fill="' + fill + '" stroke="#FFFFFF"' + (faint ? ' fill-opacity="0.18"' : "") + "/>";
      }
      function word(r, a, s, size, ink, faint) {
        var p = at(r, a);
        return '<text x="' + f2(p[0]) + '" y="' + f2(p[1] + size * 0.35) + '" text-anchor="middle" font-size="' + size + '" ' + (faint ? 'class="lab" opacity="0.3" style="font-size:' + size + 'px"' : 'fill="' + ink + '"') + ">" + s + "</text>";
      }
      function some(from, n) { for (var k = from; k < from + n; k++) if (fits(k, v)) return true; return false; }
      for (var i = 0; i < 4; i++) {
        var no = !some(16 * i, 16);
        out += sector(0, 27, 90 * i, 90 * (i + 1), BASE[L[i]], no) + word(17, 90 * i + 45, L[i], 14, "#111827", no);
        for (var j = 0; j < 4; j++) {
          var u = 90 * i + 22.5 * j, f = 16 * i + 4 * j;
          no = !some(f, 4);
          out += sector(27, 56, u, u + 22.5, BASE[L[j]], no) + word(43, u + 11.25, L[j], 12, "#111827", no);
          for (var k = 0; k < 4; k = e) {
            for (var e = k + 1; e < 4 && CODE[f + e] === CODE[f + k];) e++;
            var kind = KIND[ONE[CODE[f + k]][1]], a0 = u + 5.625 * k, any = some(f + k, e - k);
            for (var n = k; n < e; n++) out += sector(56, R, u + 5.625 * n, u + 5.625 * (n + 1), kind[0], !fits(f + n, v)).replace('stroke="#FFFFFF"', "") + word(84, u + 5.625 * (n + 0.5), L[n], 9, "#111827", !fits(f + n, v));
            out += word(106, a0 + 2.8125 * (e - k), ONE[CODE[f + k]][0], 10, kind[1], !any);
          }
        }
      }
      var few = names.length <= 8, x = 262;
      out += '<text class="lab" x="' + x + '" y="24" font-weight="bold">' + [v.first, v.second, v.third].map(function (a) { return a ? L[a - 1] : "?"; }).join(" ") + "</text>";
      names.forEach(function (a, n) {
        var o = ONE[a], kind = KIND[o[1]], px = few ? x : x + 58 * (n % 3), y = few ? 40 + 26 * n : 40 + 26 * Math.floor(n / 3);
        out += '<rect x="' + px + '" y="' + y + '" width="36" height="20" rx="4" fill="' + kind[0] + '"/><text x="' + (px + 18) + '" y="' + (y + 14.5) + '" text-anchor="middle" font-size="12" fill="' + kind[1] + '">' + o[0] + "</text>";
        if (few) out += '<text class="lab" x="' + (px + 43) + '" y="' + (y + 14.5) + '" font-size="12" style="font-size:12px">' + (a === "*" ? (vi ? "hết chuỗi" : "end of the chain") : "\u2013" + o[2]) + "</text>";
      });
      return out;
    },
  };
})());
