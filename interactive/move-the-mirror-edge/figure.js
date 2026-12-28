/* M3, chapter 9: what passes a film of 150 nm of a clear conductor on glass, when the number of free electrons changes. See figure.yaml. The still twin is figs/M3/m3-09-edge-of-the-mirror.py. */
chbFigure("move-the-mirror-edge", (function () {
  var W = 440, H = 270, X0 = 52, X1 = 422, Y0 = 220, Y1 = 34, RED = "#B91C1C", BLUE = "#1D4ED8";
  var E = 1.602176634e-19, ME = 0.35 * 9.1093837e-31, EPS = 8.8541878128e-12, C = 299792458, BOUND = 4, MOVE = 30e-4, THICK = 0.15, GLASS = 1.5;
  function mul(a, b) { return [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]]; }
  function add(a, b) { return [a[0] + b[0], a[1] + b[1]]; }
  function div(a, b) { var q = b[0] * b[0] + b[1] * b[1]; return [(a[0] * b[0] + a[1] * b[1]) / q, (a[1] * b[0] - a[0] * b[1]) / q]; }
  function root(a) { var r = Math.hypot(a[0], a[1]), x = Math.sqrt((r + a[0]) / 2), y = Math.sqrt((r - a[0]) / 2); return [x, a[1] < 0 ? -y : y]; }
  function edge(many) { return 2e6 * Math.PI * C * Math.sqrt(EPS * BOUND * ME / (many * 1e26 * E * E)); }
  function passes(many, w) {
    var om = 2e6 * Math.PI * C / w, k = many * 1e26 * E * E / (EPS * ME), g = om * E / (MOVE * ME), n, x, co, si, one = [1, 0], j = [0, 1], b, c, e, h, s;
    n = root(add([BOUND, 0], mul([-k, 0], div(one, [om * om, g]))));
    x = mul([2 * Math.PI * THICK / w, 0], n);
    co = [Math.cos(x[0]) * Math.cosh(x[1]), -Math.sin(x[0]) * Math.sinh(x[1])];
    si = [Math.sin(x[0]) * Math.cosh(x[1]), Math.cos(x[0]) * Math.sinh(x[1])];
    b = mul([0, -1], div(si, n)); c = mul([0, -1], mul(si, n));
    e = add(co, mul(b, [GLASS, 0])); h = add(c, mul(co, [GLASS, 0]));
    s = add(e, h);
    return 100 * GLASS * 4 / (s[0] * s[0] + s[1] * s[1]);
  }
  function X(w) { return X0 + (X1 - X0) * (w - 0.3) / 4.7; }
  function Y(p) { return Y0 - (Y0 - Y1) * p / 100; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(cls, x, y, s, anchor, extra) { return '<text class="' + cls + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra ? " " + extra : "") + ">" + s + "</text>"; }
  function curve(many, t) { var d = "", i, w; for (i = 0; i <= 188; i++) { w = 0.3 + i * 0.025; d += (i ? "L" : "M") + t.f2(X(w)) + " " + t.f2(Y(passes(many, w))); } return d; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { edge: edge(v.many), green: passes(v.many, 0.55), warm: passes(v.many, 2), say: v.many <= 5 ? "few" : v.many <= 20 ? "good" : v.many <= 45 ? "red" : "metal" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", i, x = X(m.edge), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      [["#6D28D9", 0.4, 0.45], ["#1D4ED8", 0.45, 0.5], ["#15803D", 0.5, 0.57], ["#EAB308", 0.57, 0.6], ["#EA580C", 0.6, 0.64], ["#B91C1C", 0.64, 0.7]].forEach(function (s) {
        out.push('<rect x="' + t.f2(X(s[1])) + '" y="' + Y1 + '" width="' + t.f2(X(s[2]) - X(s[1])) + '" height="' + (Y0 - Y1) + '" fill="' + s[0] + '" fill-opacity="0.25"/>');
      });
      for (i = 0; i <= 100; i += 20) {
        out.push('<line x1="' + X0 + '" x2="' + X1 + '" y1="' + t.f2(Y(i)) + '" y2="' + t.f2(Y(i)) + '" stroke="currentColor" stroke-opacity="' + (i ? 0.15 : 0.9) + '"/>', text("num", X0 - 6, Y(i) + 4, String(i), "end"));
      }
      for (i = 1; i <= 5; i++) { out.push(text("num", X(i), Y0 + 17, String(i))); }
      out.push('<line x1="' + X0 + '" x2="' + X0 + '" y1="' + Y0 + '" y2="' + (Y1 - 6) + '" stroke="currentColor"/>');
      out.push(text("lab", 14, 16, vi ? "ánh sáng đi qua, %" : "light that passes, %", "start"), text("lab", (X0 + X1) / 2, H - 14, vi ? "bước sóng, µm" : "wavelength, µm"));
      out.push('<path d="' + curve(1, t) + '" fill="none" stroke-width="1.4" stroke-dasharray="6 4" ' + ink("stroke", BLUE) + "/>");
      out.push('<path d="' + curve(v.many, t) + '" fill="none" stroke-width="2.4" ' + ink("stroke", RED) + "/>");
      out.push('<line x1="' + t.f2(x) + '" x2="' + t.f2(x) + '" y1="' + Y0 + '" y2="' + (Y0 - 24) + '" stroke-width="3" ' + ink("stroke", RED) + "/>");
      out.push(text("lab", x + (x > 330 ? -6 : 6), Y0 - 16, vi ? "mép" : "edge", x > 330 ? "end" : "start", ink("fill", RED)));
      return out.join("");
    },
  };
})());
