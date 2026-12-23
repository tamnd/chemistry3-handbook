/* A1, chapter 6: the rule of Davies and the limiting law for an ion with one, two or three charges; see figure.yaml. */
chbFigure("gamma-slider", (function () {
  var W = 400, H = 250, L = 46, R = 386, T = 18, B = 200, A = 0.509, INK = ["#1D4ED8", "#B45309", "#86198F"];
  var SALT = [[0.001, 0.965], [0.002, 0.952], [0.005, 0.928], [0.01, 0.903], [0.02, 0.872], [0.05, 0.822], [0.1, 0.779], [0.2, 0.734], [0.3, 0.709], [0.4, 0.693], [0.5, 0.681], [0.6, 0.673], [0.7, 0.667], [0.8, 0.662], [0.9, 0.659], [1, 0.657]];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function davies(z, i) { var r = Math.sqrt(i); return Math.pow(10, -A * z * z * (r / (1 + r) - 0.3 * i)); }
  function law(z, i) { return Math.pow(10, -A * z * z * Math.sqrt(i)); }
  function X(i) { return L + (R - L) * (Math.log(i) / Math.LN10 + 3) / 3; }
  function Y(g) { return B - (B - T) * g; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function curve(f, z, hex, w, dash, o) {
    var d = "";
    for (var k = 0; k <= 90; k++) { var i = Math.pow(10, -3 + k / 30); d += (k ? "L" : "M") + X(i).toFixed(1) + " " + Y(f(z, i)).toFixed(1); }
    return '<path fill="none" stroke-width="' + w + '" stroke-opacity="' + o + '"' + (dash ? ' stroke-dasharray="6 4"' : "") + " " + ink("stroke", hex) + ' d="' + d + '"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = davies(v.z, v.i), l = law(v.z, v.i), o = 100 * (1 - l / d);
      return { davies: d, law: l, gap: o, say: v.i > 0.5 ? "far" : o < 2 ? "same" : "part" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], hex = INK[v.z - 1];
      [0, 0.2, 0.4, 0.6, 0.8, 1].forEach(function (g) { out.push(line(g ? "grid" : "axis", L, Y(g), R, Y(g)), text("num", L - 6, Y(g) + 4, vi ? g.toFixed(1).replace(".", ",") : g.toFixed(1), "end")); });
      [0.001, 0.01, 0.1, 1].forEach(function (i) { out.push(line("grid", X(i), T, X(i), B), text("num", X(i), B + 15, vi ? String(i).replace(".", ",") : String(i))); });
      out.push(line("axis", L, T, L, B), text("lab", (L + R) / 2, H - 10, vi ? "lực ion, mol/L" : "ionic strength, mol/L"), text("lab", L - 6, 12, "γ"));
      [1, 2, 3].forEach(function (z) { if (z !== v.z) out.push(curve(davies, z, INK[z - 1], 1, false, 0.35)); });
      out.push(curve(law, v.z, hex, 1.5, true, 0.8), curve(davies, v.z, hex, 2.6, false, 1));
      if (v.z === 1) SALT.forEach(function (p) { out.push('<circle cx="' + X(p[0]).toFixed(1) + '" cy="' + Y(p[1]).toFixed(1) + '" r="2.6" ' + ink("fill", "#374151") + "/>"); });
      out.push(line("ref", X(v.i), T, X(v.i), B));
      out.push('<circle cx="' + X(v.i).toFixed(1) + '" cy="' + Y(m.law).toFixed(1) + '" r="4.5" class="bg" stroke-width="1.8" ' + ink("stroke", hex) + "/>");
      out.push('<circle cx="' + X(v.i).toFixed(1) + '" cy="' + Y(m.davies).toFixed(1) + '" r="5" ' + ink("fill", hex) + "/>");
      return out.join("");
    }
  };
})());
