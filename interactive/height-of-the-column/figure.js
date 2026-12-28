/* M1, chapter 2: the osmotic pressure of a solution lifts a column of water. Left: the height against the molar mass, both axes in steps of ten.
   Right: the tube, with a ruler that is ten times longer or shorter when the column asks for it. */
chbFigure("height-of-the-column", (function () {
  var BLUE = "#1D4ED8", ORANGE = "#B45309", GREY = "#6B7280", MASS = [342.3, 1000, 3000, 10000, 22800, 50000, 100000, 225000, 1000000], X0 = 66, X1 = 330, Y0 = 246, Y1 = 34;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function line(x1, y1, x2, y2, hex, wide, dash) { return '<line x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" stroke-width="' + wide + '"' + (dash ? ' stroke-dasharray="4 3"' : "") + " " + ink("stroke", hex) + "/>"; }
  function words(x, y, s, side, bold) { return '<text class="lab" style="font-size:12px' + (bold ? ";font-weight:bold" : "") + '" text-anchor="' + side + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '">' + s + "</text>"; }
  function whole(v, vi) { return vi && v < 9999.5 ? String(Math.round(v)) : String(Math.round(v)).replace(/(\d)(?=(\d{3})+$)/g, vi ? "$1\u202f" : "$1,"); }
  function up(cm) { return Y0 - (Y0 - Y1) * (Math.log(cm) / Math.LN10 + 2) / 5.5; }
  function along(mass) { return X0 + (X1 - X0) * (Math.log(mass) / Math.LN10 - 2) / 4; }
  function push(v) { return v.grams * 1000 * 8.314462618 * 298.15 / MASS[v.sort - 1]; }
  function climb(p) { return p / (997 * 9.80665) * 100; }
  return {
    view: "0 0 540 290",
    model: function (v) {
      var p = push(v), h = climb(p);
      return { mass: MASS[v.sort - 1], pressure: p, height: h, say: v.sort === 1 ? "sugar" : h > 10 ? "tall" : h >= 0.5 ? "low" : "thin" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="540" height="290"/>'], i, x, y, top, full, unit, hue = v.sort === 1 ? ORANGE : BLUE,
        marks = vi ? ["1 mm", "1 cm", "10 cm", "1 m", "10 m"] : ["1 mm", "1 cm", "10 cm", "1 m", "10 m"], a = v.grams * 1000 * 8.314462618 * 298.15 / (997 * 9.80665) * 100;
      /* The graph. */
      for (i = 0; i < 5; i++) { y = up(Math.pow(10, i - 1)); out.push(line(X0, y, X1, y, GREY, 0.4), words(X0 - 6, y + 4, marks[i], "end")); }
      for (i = 2; i <= 6; i++) { x = X0 + (X1 - X0) * (i - 2) / 4; out.push(line(x, Y0, x, Y0 + 4, GREY, 1), words(x, Y0 + 18, vi && i === 6 ? "1 triệu" : whole(Math.pow(10, i), vi), i === 6 ? "end" : "middle")); }
      out.push(line(X0, Y0, X1, Y0, GREY, 1.4), line(X0, Y0, X0, Y1, GREY, 1.4), words(X0, 20, vi ? "chiều cao cột nước" : "height of the column", "start"), words(X1, 282, vi ? "khối lượng mol, g/mol" : "molar mass in g/mol", "end"));
      out.push(line(along(100), up(a / 100), along(1e6), up(a / 1e6), GREY, 1.6));
      for (i = 0; i < 9; i++) { out.push('<circle r="2.6" cx="' + along(MASS[i]).toFixed(1) + '" cy="' + up(a / MASS[i]).toFixed(1) + '" ' + ink("fill", GREY) + "/>"); }
      out.push('<circle r="6" cx="' + along(m.mass).toFixed(1) + '" cy="' + up(m.height).toFixed(1) + '" ' + ink("fill", hue) + "/>");
      /* The tube. Its ruler is 1 cm, 10 cm, 1 m, 10 m or 20 m long. */
      full = m.height > 1000 ? 2000 : m.height > 100 ? 1000 : m.height > 10 ? 100 : m.height > 1 ? 10 : 1;
      unit = full >= 100 ? full / 100 + " m" : full + " cm";
      top = 226 - 176 * m.height / full;
      out.push('<rect x="414" y="' + top.toFixed(1) + '" width="22" height="' + (226 - top).toFixed(1) + '" fill-opacity="0.45" fill="' + hue + '"/>', line(414, top, 436, top, hue, 2));
      out.push(line(414, 44, 414, 226, GREY, 1.4), line(436, 44, 436, 226, GREY, 1.4), '<rect x="390" y="226" width="70" height="30" rx="4" fill-opacity="0.45" fill="' + hue + '" stroke-width="1.4" ' + ink("stroke", GREY) + "/>");
      for (i = 0; i <= 10; i++) { y = 226 - 17.6 * i; out.push(line(446, y, i % 5 ? 452 : 458, y, GREY, 1)); }
      out.push(line(446, 50, 446, 226, GREY, 1.2), words(464, 54, unit, "start", true), words(464, 230, "0", "start", true));
      out.push(words(425, 20, vi ? "thước này dài " + unit : "this ruler is " + unit + " long", "middle"), words(425, 276, vi ? v.grams + " g trong một lít" : v.grams + " g in a litre", "middle"));
      return out.join("");
    }
  };
})());
