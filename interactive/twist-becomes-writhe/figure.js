/* B3, chapter 3: a ring of 5250 pairs, with 500 turns at rest. Missing turns sit in the twist or in the coil, and Lk = Tw + Wr; see figure.yaml.
   coil() is the same line as in figs/B3/_b3_03.py: with k crossings, all with the sign -1. The still twin is figs/B3/b3-03-twist-becomes-writhe.py. */
chbFigure("twist-becomes-writhe", (function () {
  var W = 440, H = 316, REST = 500, CALM = "#1E3A8A", INKS = ["#1E3A8A", "#5B3576", "#8E2F63", "#A3264F", "#BE123C"], COIL = "#B45309", GREY = "#6B7280";
  var HIGH = [0, 56, 38, 27, 21], LONG = 640;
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
  function coil(k, a) {
    var p = [], n = 480, t, i;
    for (i = 0; i < n; i++) {
      t = 2 * Math.PI * i / n + 0.013;
      p.push(k === 0 ? [0.62 * a * Math.cos(t), 0.5 * a * Math.sin(t), 0] :
        [a * Math.cos(t), HIGH[k] * Math.sin((k + 1) * t) * (1 + 0.12 * Math.cos(t) * Math.cos(t)), 40 * Math.sin(t) * Math.cos((k + 1) * t)]);
    }
    return p;
  }
  function long(p) { return p.reduce(function (s, a, i) { var b = p[(i + 1) % p.length]; return s + Math.hypot(b[0] - a[0], b[1] - a[1]); }, 0); }
  function ring(k) {
    var a = 30, b = LONG, m;
    for (var i = 0; i < 30; i++) { m = (a + b) / 2; if (long(coil(k, m)) > LONG) b = m; else a = m; }
    return coil(k, a);
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      if (v.cut) return { lk: REST, tw: REST, wr: 0, say: "cut" };
      return { lk: REST - v.m, tw: REST - v.m + v.c, wr: v.c ? -v.c : 0, say: v.c > v.m ? "tight" : v.m === 0 ? "rest" : v.c === 0 ? "twist" : v.c < v.m ? "shared" : "coil" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', c = v.cut ? 0 : v.c, p = ring(c), n = p.length;
      var hex = INKS[Math.min(4, Math.abs(m.tw - REST))], parts = [], i, k, q, d, cx = 220, cy = 104;
      for (i = 0; i < n; i += 4) {
        d = "M"; q = 0;
        for (k = 0; k <= 5; k++) { var a = p[(i + k) % n]; d += (k ? "L" : "") + f1(cx + a[0]) + " " + f1(cy - a[1]); q += a[2]; }
        parts.push([q, '<path fill="none" style="stroke:var(--paper, #fff)" stroke-width="15" d="' + d + '"/><path fill="none" stroke-width="7" d="' + d + '" ' + ink("stroke", hex) + "/>" +
          '<path fill="none" style="stroke:var(--paper, #fff)" stroke-width="1.6" d="' + d + '"/>']);
      }
      parts.sort(function (a, b) { return a[0] - b[0]; });
      parts.forEach(function (a) { out += a[1]; });
      if (v.cut) out += '<path style="stroke:var(--paper, #fff)" stroke-width="5" d="M 214 12 L 220 19"/>' + text(220, 42, vi ? "một mạch bị cắt" : "one strand is cut");
      function X(x) { return 40 + 36 * (x - 495); }
      out += axis(X(495), 262, X(505), 262);
      for (k = 495; k <= 505; k++) out += axis(X(k), 257, X(k), 267) + (k % 5 === 0 || k === m.lk || k === m.tw ? text(X(k), 281, k) : "");
      out += line(X(REST), 246, X(REST), 270, CALM, 1.5, "3 3") + text(X(REST) + 4, 303, vi ? "khi nghỉ: 500 vòng" : "at rest: 500 turns");
      if (m.wr) {
        out += line(X(m.tw), 236, X(m.lk) + 9, 236, COIL, 2.4) + '<path d="M ' + f1(X(m.lk) + 1) + " 236 l 10 -5 l 0 10 Z\" " + ink("fill", COIL) + "/>" + text((X(m.tw) + X(m.lk)) / 2, 228, "Wr = \u2212" + v.c);
      }
      out += '<circle cx="' + f1(X(m.tw)) + '" cy="262" r="6.5" ' + ink("fill", hex) + "/>" + text(X(m.tw) + 12, 240, "Tw", "start");
      out += '<path d="M ' + f1(X(m.lk)) + ' 252 l 9 10 l -9 10 l -9 -10 Z" fill="none" stroke-width="2.2" ' + ink("stroke", GREY) + "/>" + text(X(m.lk) - 12, 240, "Lk", "end");
      return out;
    },
  };
})());
