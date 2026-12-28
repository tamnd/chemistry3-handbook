/* P9, chapter 1: as many excited molecules as photons that are taken, and the colour sets the energy of each; see figure.yaml. The still picture is
   figs/P9/p9-01-pictures.py (one_one). */
chbFigure("one-photon-one-molecule", (function () {
  var W = 420, H = 250, K = 119626.565638697, MARKS = [[250, 91, 75, 110], [385, 91, 58, 134], [420, 91, 43, 184], [450, 29, 78, 216], [490, 14, 116, 144], [530, 21, 128, 61], [575, 138, 122, 0], [600, 194, 90, 12], [650, 192, 34, 34], [750, 139, 26, 26]];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function hue(nm) {
    var k = 0, a, b, u, out = "#";
    while (k < MARKS.length - 2 && nm > MARKS[k + 1][0]) k += 1;
    a = MARKS[k];
    b = MARKS[k + 1];
    u = (nm - a[0]) / (b[0] - a[0]);
    [1, 2, 3].forEach(function (i) { out += ("0" + Math.round(a[i] + u * (b[i] - a[i])).toString(16)).slice(-2); });
    return out;
  }
  function light(x0, y0, x1, y1, nm, w) {
    var long = Math.sqrt((x1 - x0) * (x1 - x0) + (y1 - y0) * (y1 - y0)), ux = (x1 - x0) / long, uy = (y1 - y0) / long, bx = x1 - 8 * ux, by = y1 - 8 * uy;
    return '<line stroke-width="' + w + '" ' + ink("stroke", hue(nm)) + ' x1="' + x0.toFixed(1) + '" y1="' + y0.toFixed(1) + '" x2="' + bx.toFixed(1) + '" y2="' + by.toFixed(1) + '"/><path ' + ink("fill", hue(nm)) + ' d="M' +
      x1.toFixed(1) + " " + y1.toFixed(1) + "L" + (bx - 4 * uy).toFixed(1) + " " + (by + 4 * ux).toFixed(1) + "L" + (bx + 4 * uy).toFixed(1) + " " + (by - 4 * ux).toFixed(1) + 'Z"/>';
  }
  var HOT = "#B45309", GREY = "#6B7280";

  function star(x, y, r) {
    var d = "", k, a, q;
    for (k = 0; k < 10; k += 1) {
      a = -Math.PI / 2 + k * Math.PI / 5;
      q = k % 2 ? 0.42 * r : r;
      d += (k ? "L" : "M") + (x + q * Math.cos(a)).toFixed(1) + " " + (y + q * Math.sin(a)).toFixed(1);
    }
    return '<path ' + ink("fill", HOT) + ' d="' + d + 'Z"/>';
  }
  function ball(x, y, r, hot) { return '<circle fill-opacity="' + (hot ? 0.25 : 0.35) + '" ' + ink("fill", hot ? HOT : GREY) + ' cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '"/><circle fill="none" stroke-width="1" ' + ink("stroke", hot ? HOT : GREY) + ' cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.round(v.n);
      return { stars: n, each: K / v.nm, sum: n * 198.644585714893 / v.nm, say: n === 0 ? "dark" : v.nm < 500 ? "large" : v.nm <= 600 ? "middle" : "small" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, x, y, h = 160 * m.each / 300;
      out.push(text("lab", 62, 16, vi ? "photon" : "photons"), text("lab", 218, 16, vi ? "phân tử" : "molecules"), text("lab", 372, 16, vi ? "mỗi ngôi sao" : "each star"));
      for (k = 0; k < m.stars; k += 1) {
        x = 12 + 36 * (k % 3);
        y = 40 + 20 * Math.floor(k / 3);
        out.push(light(x, y, x + 28, y, v.nm, 2.4));
      }
      for (k = 0; k < 30; k += 1) {
        x = 150 + 34 * (k % 5);
        y = 44 + 35 * Math.floor(k / 5);
        out.push(ball(x, y, 11, (k * 7) % 30 < m.stars));
        if ((k * 7) % 30 < m.stars) out.push(star(x, y, 8));
      }
      out.push('<line class="axis" x1="332" x2="412" y1="220" y2="220"/>');
      if (m.stars) out.push('<rect x="352" y="' + (220 - h).toFixed(1) + '" width="40" height="' + h.toFixed(1) + '" fill-opacity="0.6" ' + ink("fill", hue(v.nm)) + "/>", text("num", 372, 214 - h, t.num(m.each, 0)), text("num", 372, 236, "kJ/mol"));
      return out.join("");
    },
  };
})());
