/* B3, chapter 14: the lower strand of a DNA changes its partner, letter by letter, from the fixed letters GG to the left. The input wrong puts another letter at this place of the DNA,
   counted from GG; see figure.yaml. The text is invented for the page and is the same as in figs/B3/_b3_14.py. The still twin is figs/B3/b3-14-helix-opens.py. */
chbFigure("helix-opens", (function () {
  var W = 440, H = 214, P = 15.2, X0 = 16, TARGET = "ACTTGCATGAACTCTAGTCA", DNA = "#1E3A8A", RNA = "#86198F", RED = "#BE123C", GG = "#B45309";
  var OTHER = { A: "T", T: "A", G: "C", C: "G" }, SWAP = { A: "C", C: "A", G: "T", T: "G" };
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, s, anchor) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function axis(x1, y1, x2, y2) { return '<line class="axis" x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '"/>'; }
  function line(x1, y1, x2, y2, hex, w, dash) {
    return '<line x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '" stroke-width="' + w + '"' + (dash ? ' stroke-dasharray="' + dash + '"' : "") + " " + ink("stroke", hex) + "/>";
  }
  function box(x, y, w, h, hex, o) {
    return '<rect x="' + f1(x) + '" y="' + f1(y) + '" width="' + f1(w) + '" height="' + f1(Math.max(h, 0)) + '" fill="' + hex + '" fill-opacity="' + o + '" stroke-width="1.3" ' + ink("stroke", hex) + "/>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var bad = v.wrong && v.n >= v.wrong ? 1 : 0;
      return { good: v.n - bad, wrong: bad, still: 20 - v.n, say: v.n === 0 ? "shut" : bad ? (v.wrong <= 10 ? "near" : "far") : v.n <= 3 ? "first" : v.n === 20 ? "all" : "run" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, a = 22 - v.n, b = 21, no = v.wrong ? 22 - v.wrong : -1;
      var top = "GA" + TARGET + "TGGCA", guide = TARGET.replace(/T/g, "U");
      if (no >= 0) top = top.slice(0, no) + SWAP[top[no]] + top.slice(no + 1);
      function mid(k) { return X0 + (k + 0.5) * P; }
      function cell(k, y, s, hex, strong) { return box(X0 + k * P, y - 9, P, 18, hex, strong ? 0.42 : 0.13) + text(mid(k), y + 4, s); }
      var T = 48, S = 73, L = 112, R = 137, F = 166;
      for (k = 0; k < 27; k++) {
        var open = k >= a && k <= b, no1 = k === no;
        if (open && !no1) out += line(mid(k), L + 9, mid(k), R - 9, RNA, 2);
        if (!open) out += line(mid(k), T + 9, mid(k), S - 9, DNA, 2);
        out += cell(k, T, top[k], no1 ? RED : k === 23 || k === 24 ? GG : DNA, no1 || k === 23 || k === 24) + cell(k, open ? L : S, OTHER[top[k]], no1 ? RED : DNA, no1);
      }
      if (v.n) out += line(mid(a), L - 9, mid(a - 1), S + 9, DNA, 1.4) + line(mid(b), L - 9, mid(b + 1), S + 9, DNA, 1.4);
      for (k = 2; k < 22; k++) out += cell(k, k >= a ? R : F, guide[k - 2], RNA, false);
      if (v.n && v.n < 20) out += line(mid(a), R + 9, mid(a - 1), F - 9, RNA, 1.4);
      out += text(X0 + 24 * P, 28, "GG") + text(X0 + 27 * P, 28, "3\u2032", "end") + text(X0, 28, "5\u2032", "start");
      out += line(X0 + 22 * P, 24, X0 + 17 * P, 24, GG, 2) + '<path d="M ' + f1(X0 + 16.4 * P) + ' 24 l 11 -5 l 0 10 Z" ' + ink("fill", GG) + "/>" + text(X0 + 16 * P, 28, vi ? "xoắn mở theo hướng này" : "the helix opens this way", "end");
      out += text(X0 + 22.4 * P, L + 4, vi ? "đổi bạn cặp" : "changes", "start") + text(X0 + 22.4 * P, R + 4, vi ? "mạch RNA" : "the RNA", "start");
      if (no >= 0) out += text(mid(no), 200, vi ? "chữ sai" : "wrong letter") + line(mid(no), 188, mid(no), F + 11, RED, 1.4);
      return out;
    },
  };
})());
