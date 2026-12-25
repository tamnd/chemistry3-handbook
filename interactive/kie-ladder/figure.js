/* O3, chapter 8: the lowest floors of H and D at the start and on the pass. The still picture is figs/O3/o3-08-gap-gone-at-the-pass.py. */
chbFigure("kie-ladder", (function () {
  var W = 460, H = 290, HALF = 0.01196266 / 2, R = 0.008314462618, TOP = 46, LIGHT = "#0F6868", HEAVY = "#86198F";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra ? " " + extra : "") + ">" + s + "</text>";
  }
  function line(x1, y1, x2, y2, extra) {
    return "<line " + extra + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"/>';
  }
  // a road through points, flat at each of them
  function road(p, Y) {
    var out = [], i, k, u;
    for (i = 1; i < p.length; i++) for (k = 0; k <= 30; k++) {
      u = (1 - Math.cos(Math.PI * k / 30)) / 2;
      out.push((p[i - 1][0] + (p[i][0] - p[i - 1][0]) * k / 30).toFixed(2) + "," + Y(p[i - 1][1] + (p[i][1] - p[i - 1][1]) * u).toFixed(2));
    }
    return out.join(" ");
  }
  function Y(e) { return 258 - 3.2 * e; }
  function up(x, e0, e1, hex) {
    return line(x, Y(e0), x, Y(e1) + 5, 'stroke-width="1.8" ' + ink("stroke", hex)) +
      '<polygon points="' + (x - 4) + "," + (Y(e1) + 8).toFixed(2) + " " + (x + 4) + "," + (Y(e1) + 8).toFixed(2) + " " + x + "," + Y(e1).toFixed(2) + '" ' + ink("fill", hex) + "/>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var gap = HALF * (v.high - v.low), more = gap * (1 - v.left / 100), q = v.low / v.high;
      return { gap: gap, more: more, ratio: Math.exp(more / (R * (v.temp + 273.15))),
        say: q < 0.7 || q > 0.8 ? "odd" : v.left === 0 ? "full" : v.left === 100 ? "none" : "part" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], part = v.left / 100, wall = "", i;
      var rows = [["H", HALF * v.high, LIGHT, 50, 70, 352], ["D", HALF * v.low, HEAVY, 32, 92, 372]];
      for (i = 0; i < 20; i++) wall += (70 + 1.5 * i).toFixed(2) + "," + Y(27 * Math.pow(1 - i / 20, 2)).toFixed(2) + " ";
      out.push('<polyline fill="none" stroke-width="2.2" style="stroke:var(--ink, #1a1a1a)" stroke="#1a1a1a" points="' + wall + road([[100, 0], [300, TOP], [440, -4]], Y) + '"/>');
      rows.forEach(function (r) {
        var top = TOP + part * r[1], bar = 'stroke-width="3.4" ' + ink("stroke", r[2]), side = part ? 0 : r[0] === "H" ? -1.7 : 1.7;
        out.push(line(r[4], Y(top), 256, Y(top), 'stroke-width="1" stroke-dasharray="2 4" ' + ink("stroke", r[2])));
        out.push(line(62, Y(r[1]), 142, Y(r[1]), bar), line(258, Y(top) + side, 342, Y(top) + side, bar), up(r[4], r[1], top, r[2]));
        out.push(text("lab", r[3], Y(r[1]) + 5, r[0], "middle", ink("fill", r[2])), text("lab", r[5], Y(top) + 5, r[0], "middle", ink("fill", r[2])));
      });
      out.push(text("lab", 100, 280, vi ? "lúc đầu" : "start"), text("lab", 300, 20, vi ? "trên đèo" : "on the pass"));
      return out.join("");
    },
  };
})());
