/* M1, chapter 3: coils of three sizes go through a column. At each step a coil goes on one place or rests in a hole. The chance numbers come from
   a fixed row for each run, so that a run can be looked at again. */
chbFigure("sort-the-crowd", (function () {
  var BLUE = "#1D4ED8", ORANGE = "#B45309", GREY = "#6B7280", GREEN = "#0F6868", GO = [0.90, 0.62, 0.42], INK = [ORANGE, GREEN, BLUE], R = [6, 4.6, 3.4], X0 = 74, X1 = 446;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function line(x1, y1, x2, y2, hex, wide, dash) { return '<line x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" stroke-width="' + wide + '"' + (dash ? ' stroke-dasharray="4 3"' : "") + " " + ink("stroke", hex) + "/>"; }
  function words(x, y, s, side, bold) { return '<text class="lab" style="font-size:12px' + (bold ? ";font-weight:bold" : "") + '" text-anchor="' + side + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '">' + s + "</text>"; }
  function path(points, hex, wide, dash) { return '<path fill="none" d="M' + points.map(function (q) { return q[0].toFixed(1) + " " + q[1].toFixed(1); }).join("L") + '" stroke-width="' + wide + '"' + (dash ? ' stroke-dasharray="4 3"' : "") + " " + ink("stroke", hex) + "/>"; }
  function disc(x, y) { return '<circle r="5" cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" ' + ink("fill", BLUE) + "/>"; }
  function diamond(x, y) { return '<path class="bg" stroke-width="2" d="M' + (x - 6).toFixed(1) + " " + y.toFixed(1) + 'l6 -6l6 6l-6 6z" ' + ink("stroke", ORANGE) + "/>"; }
  function number(v, vi) { return String(Math.round(v / 100) * 100).replace(/(\d)(?=(\d{3})+$)/g, vi ? "$1\u202f" : "$1,"); }
  /* Where each coil stands after the steps, and at which step it has left (0: still inside). */
  function run(steps, lot) {
    var x = 1000 * lot + 7, out = [], g, i, s, at, left;
    for (i = 0; i < 5; i++) { x = x * 16807 % 2147483647; }
    for (g = 0; g < 3; g++) {
      for (i = 0; i < 12; i++) {
        at = 0; left = 0;
        for (s = 1; s <= 110; s++) {
          x = x * 16807 % 2147483647;
          if (s <= steps && !left && x / 2147483647 < GO[g]) { at++; if (at === 30) { left = s; } }
        }
        out.push([g, at, left]);
      }
    }
    return out;
  }
  function gone(way, g) { return way.filter(function (w) { return w[0] === g && w[2]; }).length; }
  return {
    view: "0 0 540 290",
    model: function (v) {
      var way = run(v.steps, v.lot), a = gone(way, 0), b = gone(way, 1), c = gone(way, 2);
      return { big: a, mid: b, small: c, say: v.steps === 0 ? "start" : !a ? "early" : !c && b < 12 ? "first" : c === 12 ? "last" : "both" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="540" height="290"/>'], way = run(v.steps, v.lot), g, s, h, n, i, x, y,
        name = vi ? ["lớn", "vừa", "nhỏ"] : ["large", "middle", "small"], left = [m.big, m.mid, m.small];
      out.push('<rect x="' + X0 + '" y="28" width="' + (X1 - X0) + '" height="132" fill="none" stroke-width="1.2" ' + ink("stroke", GREY) + "/>");
      out.push(words(X0, 20, vi ? "đầu vào" : "start", "start"), words(X1, 20, vi ? "cuối cột" : "end of the column", "end"), words(X1 + 10, 20, vi ? "đã ra" : "outside", "start"));
      for (g = 0; g < 3; g++) {
        out.push(words(X0 - 8, 54 + 44 * g, name[g], "end", true), words(X1 + 10, 54 + 44 * g, vi ? left[g] + " trên 12" : left[g] + " of 12", "start", true));
        for (i = 0; i < 12; i++) {
          if (!way[12 * g + i][2]) {
            x = X0 + 8 + (X1 - X0 - 16) * way[12 * g + i][1] / 30; y = 34 + 44 * g + 2.9 * i;
            out.push('<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + R[g] + '" fill-opacity="0.45" fill="' + INK[g] + '" stroke-width="1" ' + ink("stroke", INK[g]) + "/>");
          }
        }
      }
      out.push(line(X0, 248, X1, 248, GREY, 1.4));
      for (s = 0; s <= 110; s += 10) {
        x = X0 + (X1 - X0) * s / 110; h = 0;
        out.push(line(x, 248, x, 252, GREY, 1));
        if (s % 20 === 0) { out.push(words(x, 265, String(s), "middle")); }
        for (g = 0; g < 3; g++) {
          n = way.filter(function (w) { return w[0] === g && w[2] > s && w[2] <= s + 10; }).length;
          if (n) { out.push('<rect x="' + x.toFixed(1) + '" y="' + (248 - 5.6 * (h + n)).toFixed(1) + '" width="' + ((X1 - X0) / 11).toFixed(1) + '" height="' + (5.6 * n).toFixed(1) + '" fill-opacity="0.45" fill="' + INK[g] + '" stroke-width="1" ' + ink("stroke", INK[g]) + "/>"); h += n; }
        }
      }
      x = X0 + (X1 - X0) * v.steps / 110;
      out.push(line(x, 248, x, 172, GREY, 1.2, true), words(X1, 282, vi ? "bước mà chúng ra khỏi cột" : "the step at which they leave", "end"));
      return out.join("");
    }
  };
})());
