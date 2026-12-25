/* T1, chapter 5: you turn the valve of the purge, and the ammonia, the recycle and the argon follow; see figure.yaml. */
chbFigure("rec-purge-slider", (function () {
  var W = 480, H = 290, X = 0.2, BACK = "#6D28D9", GREEN = "#0F766E", OUT = "#8F5B00", BLUE = "#1F6FB8", BASE = 256, TALL = 92;
  function solve(p) {
    var used = 100 - p, before = used / X, five = before * (1 - X) / (1 - 1 / p), back = five - p, argon = 1 + back / p;
    return { ammonia: used / 2, back: back, used: 100 * used / 99, argon: 100 * argon / (argon + before), share: 100 / p };
  }
  function text(x, y, s, side, extra) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '" style="font-size:12px' + (extra || "") + '">' + s + "</text>"; }
  function band(d, colour, mol) { return '<path d="' + d + '" fill="none" stroke="' + colour + '" stroke-opacity="0.6" stroke-width="' + Math.max(1.2, mol / 32).toFixed(1) + '"/>'; }
  function graph(x0, name, colour, f, top, now, p) {
    var out = text(x0, 146, name, "start", ";fill:" + colour), d = "", a;
    function px(q) { return x0 + 164 * q / 50; }
    function py(y) { return BASE - TALL * y / top; }
    [0, 0.5, 1].forEach(function (k) { out += '<line class="axis" x1="' + x0 + '" x2="' + (x0 + 164) + '" y1="' + py(k * top) + '" y2="' + py(k * top) + '" style="stroke-opacity:' + (k ? 0.2 : 1) + '"/>' + text(x0 - 6, py(k * top) + 4, String(k * top), "end"); });
    [0, 10, 20, 30, 40, 50].forEach(function (q) { out += '<line class="axis" x1="' + px(q) + '" x2="' + px(q) + '" y1="' + BASE + '" y2="' + (BASE + 4) + '"/>' + text(px(q), BASE + 16, String(q)); });
    for (a = 2; a <= 50; a += 0.5) d += (a > 2 ? "L" : "M") + px(a).toFixed(1) + " " + py(f(solve(a))).toFixed(1);
    return out + '<path d="' + d + '" fill="none" stroke="' + colour + '" stroke-width="2.2"/><circle cx="' + px(p).toFixed(1) + '" cy="' + py(now).toFixed(1) + '" r="5.5" fill="' + colour + '"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m = solve(v.purge);
      m.say = v.purge < 5 ? "tight" : v.purge <= 15 ? "middle" : "wide";
      return m;
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", p = v.purge, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      function n(x, d) { var a = x.toFixed(d); return vi ? a.replace(".", ",") : a; }
      out += band("M372 78V32H92V78", BACK, m.back) + band("M10 78H92", BLUE, 100) + band("M92 78H190", BLUE, m.back + 100) + band("M190 78H280", BLUE, m.back + 100 - m.ammonia) + band("M280 78H372", BLUE, m.back + p) + band("M372 78H470", OUT, p) + band("M280 78V116", GREEN, m.ammonia);
      [[160, vi ? "p.ứng" : "react"], [280, vi ? "tách" : "part"]].forEach(function (b) { out += '<rect class="bg" x="' + (b[0] - 28) + '" y="60" width="56" height="36"/><rect class="axis" x="' + (b[0] - 28) + '" y="60" width="56" height="36"/>' + text(b[0], 82, b[1]); });
      out += text(8, 62, vi ? "khí mới 100" : "fresh gas 100", "start") + text(226, 16, (vi ? "tuần hoàn " : "recycle ") + n(m.back, 0) + " mol", "middle", ";fill:" + BACK) + text(474, 62, (vi ? "xả " : "purge ") + n(p, 1) + " mol", "end", ";fill:" + OUT);
      out += text(292, 114, (vi ? "amoniac " : "ammonia ") + n(m.ammonia, 1) + " mol", "start", ";fill:" + GREEN) + text(8, 114, (vi ? "argon trước p.ứng " : "argon before the reactor ") + n(m.argon, 1) + (vi ? " %" : " percent"), "start");
      out += graph(46, vi ? "amoniac, mol" : "ammonia, mol", GREEN, function (s) { return s.ammonia; }, 50, m.ammonia, p) + graph(290, vi ? "dòng tuần hoàn, mol" : "recycle, mol", BACK, function (s) { return s.back; }, 800, m.back, p);
      return out + text(240, 286, vi ? "dòng xả, mol cho 100 mol khí mới" : "purge, mol for 100 mol of fresh gas");
    },
  };
})());
