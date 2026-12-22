/* F3, chapter 3: the heads of n coins become the bell curve; see figure.yaml. The colours are those of the chapter
   (figs/F3/_f3_03.py), mixed with the ink of the page so that they are light on a dark page. */
chbFigure("bars-to-bell", (function () {
  var W = 400, H = 216, READ = "#4C7391", CURVE = "#B3471B";
  var X0 = 20, X1 = 380, Y0 = 178, Y1 = 14, END = 3.8, TOP = 0.45;

  function X(z) { return X0 + (X1 - X0) * (z + END) / (2 * END); }
  function Y(h) { return Y0 - (Y0 - Y1) * h / TOP; }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function shares(n) {                    // the share of the ways with k heads, k = 0 to n
    var out = [Math.pow(0.5, n)], k;
    for (k = 1; k <= n; k++) out.push(out[k - 1] * (n - k + 1) / k);
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = Math.sqrt(v.n) / 2, one = 0, two = 0;
      shares(v.n).forEach(function (p, k) {
        var far = Math.abs(k - v.n / 2);
        if (far <= s + 1e-9) one += 100 * p;
        if (far <= 2 * s + 1e-9) two += 100 * p;
      });
      return { n: v.n, s: s, one: one, two: two, say: v.n < 5 ? "few" : v.n < 30 ? "some" : "many" };
    },
    draw: function (v, m, t) {
      var out = [], pts = [], z;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      shares(v.n).forEach(function (p, k) {       // a bar is 1/s wide, so its height is p s and the areas add to 1
        var mid = (k - v.n / 2) / m.s, a = X(mid - 0.5 / m.s), b = X(mid + 0.5 / m.s);
        if (Math.abs(mid) > END - 0.1) return;
        out.push('<rect x="' + t.f2(a) + '" y="' + t.f2(Y(p * m.s)) + '" width="' + t.f2(b - a) + '" height="' + t.f2(Y0 - Y(p * m.s)) +
          '" stroke-width="0.8" fill-opacity="0.4" style="' + ink("stroke", READ) + ";" + ink("fill", READ) + '"/>');
      });
      for (z = -END; z <= END + 1e-9; z += 0.05) pts.push(t.f2(X(z)) + "," + t.f2(Y(Math.exp(-z * z / 2) / Math.sqrt(2 * Math.PI))));
      out.push('<polyline fill="none" stroke-width="2" style="' + ink("stroke", CURVE) + '" points="' + pts.join(" ") + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/>');
      [-3, -2, -1, 0, 1, 2, 3].forEach(function (k) {
        out.push('<line class="tick" x1="' + t.f2(X(k)) + '" y1="' + Y0 + '" x2="' + t.f2(X(k)) + '" y2="' + (Y0 + 4) + '"/>');
        out.push(text("num", X(k), Y0 + 15, t.num(k, 0)));
      });
      out.push(text("lab", X1, Y0 + 31, t.lang === "vi" ? "khoảng cách đến trung bình, tính bằng s" : "distance from the mean, in units of s", "end"));
      return out.join("");
    },
  };
})());
