/* P9, chapter 1: one molecule in a cold crowd takes a photon and gives the energy away in steps; see figure.yaml. The still picture is
   figs/P9/p9-01-pictures.py (crowd). */
chbFigure("one-molecule-in-a-cold-crowd", (function () {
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
  var HOT = "#B45309", GREY = "#6B7280", MX = 142, MY = 128;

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
      var e = K / v.nm / 2.47895702960239, s = Math.round(v.step);
      return { one: s === 0 ? 0 : s < 3 ? e : e / 1000, others: s < 3 ? 0 : e / 1000, all: s === 0 ? 0 : e, say: ["cold", "star", "inside", "shared"][s] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], s = Math.round(v.step), i, j, x, y, a, r, h = 150 * m.one / 125;
      for (j = 0; j < 7; j += 1) for (i = 0; i < 8; i += 1) {
        x = 24 + 34 * i + (j % 2 ? 17 : 0) + 3 * Math.sin(7 * i + 3 * j);
        y = 32 + 32 * j + 3 * Math.cos(5 * i + 11 * j);
        r = Math.sqrt((x - MX) * (x - MX) + (y - MY) * (y - MY));
        if (r < 22) continue;
        a = 2.4 * i + 1.7 * j;
        out.push(ball(x, y, 7, false));
        out.push('<line stroke-width="1.1" ' + ink("stroke", GREY) + ' x1="' + (x + 8 * Math.cos(a)).toFixed(1) + '" y1="' + (y + 8 * Math.sin(a)).toFixed(1) + '" x2="' + (x + 13 * Math.cos(a)).toFixed(1) + '" y2="' + (y + 13 * Math.sin(a)).toFixed(1) + '"/>');
      }
      out.push(ball(MX, MY, s === 1 || s === 2 ? 14 : 8, s === 1 || s === 2));
      if (s === 1) out.push(light(20, 60, MX - 12, MY - 8, v.nm, 3), star(MX, MY, 10));
      if (s === 2) for (i = 0; i < 6; i += 1) {
        a = i * Math.PI / 3;
        out.push('<path fill="none" stroke-width="1.6" ' + ink("stroke", HOT) + ' d="M' + (MX + 3 * Math.cos(a)).toFixed(1) + " " + (MY + 3 * Math.sin(a)).toFixed(1) + "q" + (5 * Math.cos(a) - 5 * Math.sin(a)).toFixed(1) + " " + (5 * Math.sin(a) + 5 * Math.cos(a)).toFixed(1) + " " + (9 * Math.cos(a)).toFixed(1) + " " + (9 * Math.sin(a)).toFixed(1) + '"/>');
      }
      if (s === 3) [24, 48, 76].forEach(function (q, k) { out.push('<circle fill="none" stroke-width="' + (2.2 - 0.6 * k) + '" stroke-dasharray="3 4" ' + ink("stroke", HOT) + ' cx="' + MX + '" cy="' + MY + '" r="' + q + '"/>'); });
      // the bar of the one molecule
      out.push(text("lab", 362, 18, vi ? "phân tử này" : "this molecule"), text("lab", 362, 33, vi ? "có thêm" : "has extra"));
      out.push('<line class="axis" x1="322" x2="402" y1="208" y2="208"/><rect x="342" y="' + (208 - h).toFixed(1) + '" width="40" height="' + h.toFixed(1) + '" fill-opacity="0.6" ' + ink("fill", HOT) + "/>");
      out.push(text("num", 362, 203 - h, t.num(m.one, s === 3 ? 2 : 0) + " RT"));
      out.push(text("num", 362, 226, vi ? "bình thường: vài RT" : "usual: a few RT"));
      return out.join("");
    },
  };
})());
