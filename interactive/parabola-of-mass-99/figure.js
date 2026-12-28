/* P10, chapter 2: eight nuclides with mass number 99 on their parabola; the reader goes from one to the next; see figure.yaml. */
chbFigure("parabola-of-mass-99", (function () {
  var W = 460, H = 300, X0 = 56, X1 = 450, Y0 = 258, Y1 = 22, BLUE = "#1D4ED8", VIOLET = "#7E22CE", RUST = "#C2410C", GREY = "#6B7280";
  /* mass excess in keV from 40 to 47 protons, and the half-life */
  var EXCESS = [-77616.670, -82335.344, -85970.106, -87327.869, -87625.385, -85584.522, -82182.861, -76712.483];
  var NAME = ["Zr", "Nb", "Mo", "Tc", "Ru", "Rh", "Pd", "Ag"];
  var LIFE = [["2.1 seconds", "2,1 giây"], ["15 seconds", "15 giây"], ["65.9 hours", "65,9 giờ"], ["211,000 years", "211.000 năm"], ["it lasts", "bền"], ["16.1 days", "16,1 ngày"], ["21.4 minutes", "21,4 phút"], ["124 seconds", "124 giây"]];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, extra) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(x, y, p, q, width, hex, extra) { return '<line x1="' + x.toFixed(1) + '" y1="' + y.toFixed(1) + '" x2="' + p.toFixed(1) + '" y2="' + q.toFixed(1) + '" stroke-width="' + width + '" ' + ink("stroke", hex) + (extra || "") + "/>"; }
  function dot(x, y, r, hex) { return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '" ' + ink("fill", hex) + "/>"; }
  function px(z) { return X0 + (X1 - X0) * (z - 39.4) / 8.2; }
  function py(e) { return Y0 - (Y0 - Y1) * (e + 90) / 15; }
  var FIT = (function () {                /* the parabola a u^2 + b u + c through the eight points by least squares, u = Z - 44 */
    var s = [0, 0, 0, 0, 0], r = [0, 0, 0], k, u, e, A, i, j, f;
    for (k = 0; k < 8; k += 1) {
      u = k - 4;
      e = EXCESS[k] / 1000;
      for (i = 0; i < 5; i += 1) s[i] += Math.pow(u, i);
      for (i = 0; i < 3; i += 1) r[i] += e * Math.pow(u, i);
    }
    A = [[s[0], s[1], s[2], r[0]], [s[1], s[2], s[3], r[1]], [s[2], s[3], s[4], r[2]]];
    for (i = 0; i < 3; i += 1) for (j = 0; j < 3; j += 1) if (j !== i) {
      f = A[j][i] / A[i][i];
      A[j] = A[j].map(function (q, n) { return q - f * A[i][n]; });
    }
    return [A[0][3] / A[0][0], A[1][3] / A[1][1], A[2][3] / A[2][2]];
  })();

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = v.protons - 40, q = v.protons < 44 ? 1 : v.protons > 44 ? -1 : 0;
      return { excess: EXCESS[k] / 1000, step: q ? (EXCESS[k] - EXCESS[k + q]) / 1000 : 0, say: q > 0 ? "beta" : q < 0 ? "capture" : "bottom" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, d = "", z = v.protons, q = z < 44 ? 1 : z > 44 ? -1 : 0, hex = q > 0 ? BLUE : q < 0 ? VIOLET : RUST, s, e, n, dx, dy, u;
      for (k = -90; k <= -78; k += 4) out += line(X0 - 4, py(k), X0, py(k), 1, GREY) + text(X0 - 8, py(k) + 4, "−" + Math.abs(k), "end");
      for (k = 40; k <= 47; k += 1) out += line(px(k), Y0, px(k), Y0 + 4, 1, GREY) + text(px(k), Y0 + 18, String(k));
      out += line(X0, Y0, X1, Y0, 1.2, GREY) + line(X0, Y0, X0, Y1, 1.2, GREY);
      out += text(X0 - 46, 14, vi ? "độ dư khối lượng, MeV" : "mass excess, MeV", "start") + text(X1, Y0 + 35, vi ? "số proton" : "number of protons", "end");
      for (k = 0; k <= 74; k += 1) {
        u = -4.1 + 7.2 * k / 74;
        d += (k ? "L" : "M") + px(44 + u).toFixed(1) + " " + py(FIT[2] * u * u + FIT[1] * u + FIT[0]).toFixed(1);
      }
      out += '<path fill="none" stroke-width="1.6" d="' + d + '" ' + ink("stroke", "#B4BAC4") + "/>";
      out += text(px(43.5), 82, vi ? "đường xám: một mô hình" : "grey curve: a model");
      for (k = 40; k <= 47; k += 1) {
        out += dot(px(k), py(EXCESS[k - 40] / 1000), k === z ? 7 : 4, k === z ? hex : "#1F2328");
        if (k !== z) out += text(px(k) + (k < 43 ? -9 : k > 44 ? 9 : 0), py(EXCESS[k - 40] / 1000) + (k === 43 || k === 44 ? 22 : 5), "⁹⁹" + NAME[k - 40], k < 43 ? "end" : k > 44 ? "start" : "middle");
      }
      out += text(px(43.5), 44, "⁹⁹" + NAME[z - 40] + ": " + z + (vi ? " proton, " : " protons, ") + (99 - z) + (vi ? " neutron" : " neutrons"));
      out += text(px(43.5), 62, z === 44 ? LIFE[4][vi ? 1 : 0] : (vi ? "chu kì bán rã: " : "half-life: ") + LIFE[z - 40][vi ? 1 : 0]);
      if (q) {
        s = [px(z), py(m.excess)];
        e = [px(z + q), py(EXCESS[z + q - 40] / 1000)];
        n = Math.sqrt((e[0] - s[0]) * (e[0] - s[0]) + (e[1] - s[1]) * (e[1] - s[1]));
        dx = (e[0] - s[0]) / n;
        dy = (e[1] - s[1]) / n;
        s = [s[0] + 9 * dx, s[1] + 9 * dy];
        e = [e[0] - 7 * dx, e[1] - 7 * dy];
        out += line(s[0], s[1], e[0] - 4 * dx, e[1] - 4 * dy, 2.6, hex);
        out += '<path d="M' + e[0].toFixed(1) + " " + e[1].toFixed(1) + "L" + (e[0] - 11 * dx + 5 * dy).toFixed(1) + " " + (e[1] - 11 * dy - 5 * dx).toFixed(1) + "L" + (e[0] - 11 * dx - 5 * dy).toFixed(1) + " " + (e[1] - 11 * dy + 5 * dx).toFixed(1) + 'Z" ' + ink("fill", hex) + "/>";
        out += text((s[0] + e[0]) / 2 + 14 * q, (s[1] + e[1]) / 2 - 7, q > 0 ? "β⁻" : z === 45 ? "ε" : "ε, β⁺", q > 0 ? "start" : "end", " " + ink("fill", hex));
      }
      return out;
    },
  };
})());
