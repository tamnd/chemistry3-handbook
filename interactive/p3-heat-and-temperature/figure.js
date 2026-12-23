/* P3, chapter 3: the heat of making ammonia against the temperature, and beside it what the reactants and the products cost for
   one kelvin. The tables are those of JANAF, as in data/P3/gas-heats. See figure.yaml. */
chbFigure("p3-heat-and-temperature", (function () {
  var W = 440, H = 280, L = 48, R = 300, T0 = 24, B = 240, HEAT = "#BE123C", STOCK = "#475569", NIT = "#1D4ED8";
  /* temperature in K, heat capacity in J/(mol K), heat from 298.15 K in kJ/mol */
  var N2 = [[298.15, 29.124, 0], [400, 29.249, 2.971], [500, 29.58, 5.911], [600, 30.11, 8.894], [700, 30.754, 11.937], [800, 31.433, 15.046]];
  var H2 = [[298.15, 28.836, 0], [400, 29.181, 2.959], [500, 29.26, 5.882], [600, 29.327, 8.811], [700, 29.441, 11.749], [800, 29.624, 14.702]];
  var NH3 = [[298.15, 35.652, 0], [400, 38.716, 3.781], [500, 42.048, 7.819], [600, 45.293, 12.188], [700, 48.354, 16.872], [800, 51.235, 21.853]];
  function read(rows, T) {
    for (var i = 1; i < rows.length; i++) {
      if (T > rows[i][0]) continue;
      var a = rows[i - 1], b = rows[i], w = b[0] - a[0], x = (T - a[0]) / w, k = w / 1000;
      return { cp: a[1] + x * (b[1] - a[1]), h: (1 + 2 * x) * (1 - x) * (1 - x) * a[2] + x * (1 - x) * (1 - x) * k * a[1] + x * x * (3 - 2 * x) * b[2] + x * x * (x - 1) * k * b[1] };
    }
  }
  function real(T) { return 2 * (-45.898 + read(NH3, T).h) - read(N2, T).h - 3 * read(H2, T).h; }
  function simple(T) { return 2 * -45.898 + (2 * 35.652 - 29.124 - 3 * 28.836) / 1000 * (T - 298.15); }
  function X(T) { return L + (R - L) * (T - 290) / 520; }
  function Y(h) { return B - (B - T0) * (h + 116) / 26; }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function path(f, to) {
    var p = [], T;
    for (T = 298.15; T < to; T += 5) p.push(X(T).toFixed(1) + "," + Y(f(T)).toFixed(1));
    p.push(X(to).toFixed(1) + "," + Y(f(to)).toFixed(1));
    return p.join(" ");
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var up = read(N2, v.T).cp + 3 * read(H2, v.T).cp, down = 2 * read(NH3, v.T).cp;
      return { real: real(v.T), simple: simple(v.T), gap: up - down, up: up, down: down, say: v.T <= 400 ? "near" : v.T >= 710 && v.T <= 740 ? "factory" : "bends" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", k, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      for (k = -115; k <= -90; k += 5) out += '<line class="grid" x1="' + L + '" y1="' + Y(k).toFixed(1) + '" x2="' + R + '" y2="' + Y(k).toFixed(1) + '"/><text class="num" x="' + (L - 5) + '" y="' + (Y(k) + 4).toFixed(1) + '" text-anchor="end">\u2212' + -k + "</text>";
      for (k = 300; k <= 800; k += 100) out += '<line class="axis" x1="' + X(k) + '" y1="' + B + '" x2="' + X(k) + '" y2="' + (B + 4) + '"/><text class="num" x="' + X(k) + '" y="' + (B + 16) + '" text-anchor="middle">' + k + "</text>";
      out += '<line class="axis" x1="' + L + '" y1="' + B + '" x2="' + R + '" y2="' + B + '"/><line class="axis" x1="' + L + '" y1="' + B + '" x2="' + L + '" y2="' + T0 + '"/>';
      out += '<polyline points="' + path(simple, v.T) + '" fill="none" stroke-width="2" stroke-dasharray="6 4" style="' + ink("stroke", STOCK) + '"/>';
      out += '<polyline points="' + path(real, v.T) + '" fill="none" stroke-width="3" style="' + ink("stroke", HEAT) + '"/>';
      out += '<circle cx="' + X(v.T).toFixed(1) + '" cy="' + Y(m.simple).toFixed(1) + '" r="4.5" style="' + ink("fill", STOCK) + '"/><circle cx="' + X(v.T).toFixed(1) + '" cy="' + Y(m.real).toFixed(1) + '" r="5" style="' + ink("fill", HEAT) + '"/>';
      out += '<text class="num" x="' + 8 + '" y="13">' + (vi ? "ΔH, kJ/mol" : "ΔH in kJ/mol") + '</text><text class="num" x="' + (L + R) / 2 + '" y="' + (H - 6) + '" text-anchor="middle">' + (vi ? "nhiệt độ, K" : "temperature in K") + "</text>";
      /* what one kelvin costs */
      [[335, m.up, NIT, "N₂ + 3 H₂"], [390, m.down, HEAT, "2 NH₃"]].forEach(function (b) {
        var h = (B - T0 - 26) * b[1] / 125, s = b[1].toFixed(0);
        out += '<rect x="' + (b[0] - 18) + '" y="' + (B - h).toFixed(1) + '" width="36" height="' + h.toFixed(1) + '" style="' + ink("fill", b[2]) + ';fill-opacity:0.45"/><text class="lab" x="' + b[0] + '" y="' + (B - h - 6).toFixed(1) + '" text-anchor="middle">' + s +
          '</text><text class="num" x="' + b[0] + '" y="' + (B + 16) + '" text-anchor="middle">' + b[3] + "</text>";
      });
      out += '<line class="axis" x1="314" y1="' + B + '" x2="412" y2="' + B + '"/>';
      return out + '<text class="num" x="363" y="13" text-anchor="middle">' + (vi ? "J cho một kelvin" : "J for one kelvin") + "</text>";
    },
  };
})());
