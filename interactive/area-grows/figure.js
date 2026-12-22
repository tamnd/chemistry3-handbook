/* F1, chapter 5: the heat capacity of ice and the area under it, from 20 K up to an end that moves; see figure.yaml. The colours
   are those of the chapter (figs/F1/_f1_05.py), mixed with the ink of the page. */
chbFigure("area-grows", (function () {
  var W = 400, H = 226, CURVE = "#4C7391", AREA = "#0F6868", END = "#B3471B";
  var Y0 = 186, Y1 = 30, A = 20, B = 270, L0 = 28, L1 = 188, R0 = 226, R1 = 386, TOP = 40, MOST = 6;
  // J/K for one mole of ice at 20, 30, ... 270 K, from data/P2/iapws-ice-water
  var CP = [2.007, 4.155, 6.087, 7.882, 9.594, 11.24, 12.817, 14.321, 15.748, 17.103, 18.399, 19.651, 20.876, 22.09, 23.303, 24.523, 25.753, 26.997, 28.254, 29.524, 30.807, 32.099, 33.402, 34.712, 36.03, 37.354];

  function cp(t) { var i = Math.min(CP.length - 2, Math.floor((t - A) / 10)); return CP[i] + (CP[i + 1] - CP[i]) * ((t - A) / 10 - i); }
  function area(t) {
    var sum = 0, a = A, b;
    while (a < t) { b = Math.min(a + 10, t); sum += (cp(a) + cp(b)) / 2 * (b - a); a = b; }
    return sum;
  }
  function L(t) { return L0 + (L1 - L0) * (t - A) / (B - A); }
  function R(t) { return R0 + (R1 - R0) * (t - A) / (B - A); }
  function Y(h, top) { return Y0 - (Y0 - Y1) * h / top; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(x0, y0, x1, y1, look) {
    return "<line " + look + ' x1="' + x0.toFixed(2) + '" y1="' + y0.toFixed(2) + '" x2="' + x1.toFixed(2) + '" y2="' + y1.toFixed(2) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var h = cp(v.end);
      return { height: h, area: area(v.end), slope: h, say: v.end < 70 ? "start" : v.end < 230 ? "middle" : "end" };
    },
    draw: function (v, m, t) {
      var out = [], left = [], right = [], under = [], i, u, k, dx, dy, w, x, y;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [10, 20, 30, 40].forEach(function (h) {
        out.push(line(L0, Y(h, TOP), L1, Y(h, TOP), 'class="grid"'));
        out.push(text("num", L0 - 4, Y(h, TOP) + 3.5, h, "end"));
      });
      [1, 2, 3, 4, 5, 6].forEach(function (h) {
        out.push(line(R0, Y(h, MOST), R1, Y(h, MOST), 'class="grid"'));
        out.push(text("num", R0 - 4, Y(h, MOST) + 3.5, h, "end"));
      });
      [20, 120, 220].forEach(function (u) { out.push(text("num", L(u), Y0 + 14, u)); out.push(text("num", R(u), Y0 + 14, u)); });
      for (i = 0; i <= 125; i++) {
        u = A + 2 * i;
        left.push(t.f2(L(u)) + "," + t.f2(Y(cp(u), TOP)));
        right.push(t.f2(R(u)) + "," + t.f2(Y(area(u) / 1000, MOST)));
        if (u < v.end) under.push(t.f2(L(u)) + "," + t.f2(Y(cp(u), TOP)));
      }
      under.push(t.f2(L(v.end)) + "," + t.f2(Y(m.height, TOP)), t.f2(L(v.end)) + "," + Y0, L0 + "," + Y0);
      out.push('<polygon fill-opacity="0.35" ' + ink("fill", AREA) + ' points="' + under.join(" ") + '"/>');
      [[L0, L1], [R0, R1]].forEach(function (e) {
        out.push(line(e[0], Y0, e[1], Y0, 'class="axis"'));
        out.push(line(e[0], Y0, e[0], Y1 - 6, 'class="axis"'));
        out.push(text("lab", e[1], Y0 + 30, "K", "end"));
      });
      out.push(text("lab", L0 + 4, Y1 - 12, "J/K", "start"));
      out.push(text("lab", R0 + 4, Y1 - 12, "kJ", "start"));
      out.push('<polyline fill="none" stroke-width="1.8" ' + ink("stroke", CURVE) + ' points="' + left.join(" ") + '"/>');
      out.push('<polyline fill="none" stroke-width="1.8" ' + ink("stroke", AREA) + ' points="' + right.join(" ") + '"/>');

      // the height on the left, and the tangent with this slope on the right
      out.push(line(L(v.end), Y0, L(v.end), Y(m.height, TOP), 'stroke-width="2.2" ' + ink("stroke", END)));
      dx = (R1 - R0) / (B - A); dy = m.slope / 1000 * (Y0 - Y1) / MOST; w = 34 / Math.sqrt(dx * dx + dy * dy);
      x = R(v.end); y = Y(m.area / 1000, MOST);
      out.push(line(x - w * dx, y + w * dy, x + w * dx, y - w * dy, 'stroke-width="1.4" ' + ink("stroke", END)));
      out.push('<circle class="dot-a" r="3.4" cx="' + t.f2(L(v.end)) + '" cy="' + t.f2(Y(m.height, TOP)) + '"/>');
      out.push('<circle class="dot-a" r="3.4" cx="' + t.f2(x) + '" cy="' + t.f2(y) + '"/>');
      return out.join("");
    }
  };
})());
