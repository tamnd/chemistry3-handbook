/* E4, chapter 4: ten tenths of a melting block of salt ice; see figure.yaml. */
chbFigure("first-tenth-second-tenth", (function () {
  var W = 460, H = 270, DYE = "#9C2C6B", OWN = "#2F6FB3";
  function text(c, x, y, s, anchor, hex) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (hex ? ' style="fill:' + hex + '"' : "") + ">" + s + "</text>"; }
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function line(a, b, c, d, hex, wide, dash) {
    return '<path d="M' + a.toFixed(1) + " " + b.toFixed(1) + "L" + c.toFixed(1) + " " + d.toFixed(1) + '" style="fill:none;stroke:' + hex + ";stroke-width:" + (wide || 1) + (dash ? ";stroke-dasharray:5 4" : "") + '"/>';
  }
  function curve(points, hex, wide, dash) {
    return '<path d="M' + points.map(function (p) { return p[0].toFixed(1) + " " + p[1].toFixed(1); }).join("L") + '" style="fill:none;stroke:' + hex + ";stroke-width:" + wide + (dash ? ";stroke-dasharray:5 4" : "") + '"/>';
  }
  function keep(c) { return c / (25 + c); }
  function salt(c, n) { return 20 * (n === 1 ? 1 : Math.pow(keep(c), n - 1)) * (1 - keep(c)); }
  function px(n) { return 40 + 40.5 * (n - 0.45); }
  function py(p) { return 226 - 9.4 * p; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = salt(v.cling, v.tenth);
      return { salt: s, left: 100 * Math.pow(keep(v.cling), v.tenth), say: v.cling === 0 ? "clean" : s > 2 ? "strong" : "weak" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', n, p, me;
      for (n = 0; n <= 20; n += 5) out += line(38, py(n), 452, py(n), n ? "var(--rule, #9aa3af)" : "var(--ink, #1a1a1a)", n ? 0.6 : 1.4) + text("num", 33, py(n) + 4, "" + n, "end");
      out += line(38, 32, 38, 226, "var(--ink, #1a1a1a)", 1.2);
      for (n = 1; n <= 10; n++) {
        p = salt(v.cling, n);
        me = n === v.tenth;
        out += '<rect x="' + (px(n) - 14).toFixed(1) + '" y="' + py(p).toFixed(1) + '" width="28" height="' + Math.max(0.8, 9.4 * p).toFixed(1) + '" style="fill:' + ink(DYE) + ";fill-opacity:" + (0.12 + 0.78 * Math.min(1, p / 12)).toFixed(2) + ";stroke:" + (me ? "var(--ink, #1a1a1a)" : ink(DYE)) + ";stroke-width:" + (me ? 2.4 : 1) + '"/>';
        out += text("num", px(n), 241, "" + n);
        if (me) out += text("num", px(n), py(p) - 7 - (p < 2.4 && p > 0.4 ? 14 : 0), vi ? p.toFixed(2).replace(".", ",") : p.toFixed(2)) + '<path d="M' + (px(n) - 6).toFixed(1) + " 254l6 -8l6 8z" + '" style="fill:var(--ink, #1a1a1a)"/>';
      }
      out += line(38, py(2), 452, py(2), "var(--ink, #1a1a1a)", 1.6, true) + text("lab", 450, py(2) - 9, vi ? "cả cốc: 2 %" : "whole cup: 2 %", "end");
      if (v.mine > 0) out += '<circle cx="' + px(1).toFixed(1) + '" cy="' + py(2 * v.mine).toFixed(1) + '" r="6" style="fill:var(--paper, #fff);stroke:' + ink(OWN) + ';stroke-width:2.4"/>' + text("lab", px(1) + 20, py(2 * v.mine) + 4, vi ? "của bạn" : "yours", "start");
      out += text("lab", 6, 18, vi ? "muối, phần trăm" : "salt in percent", "start");
      return out + text("lab", v.tenth > 5 ? 38 : 452, 264, vi ? "phần mười của nước chảy ra" : "tenth of the melt", v.tenth > 5 ? "start" : "end");
    }
  };
})());
