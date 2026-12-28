/* E4, chapter 10: the iron that a water may hold at 25 degrees, for a pH and a potential that the reader chooses. The borders are computed from
   the tables NBS 270 (Wagman 1968), as in figs/E4/_e4_rbd.py; the still twin is in figs/E4/e4-10-maps.py. */
chbFigure("how-much-iron-may-dissolve", (function () {
  var W = 430, H = 270, X0 = 46, X1 = 418, Y0 = 226, Y1 = 26;
  var S = 0.05916, HEM = 0.65808, MAG = 0.88003, TURN = 0.21418;
  var BG = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
  function f1(q) { return q.toFixed(1); }
  function ink(kind, hex) { return 'style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, at, hex) {
    return '<text class="' + c + '" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (at || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function line(x1, y1, x2, y2, hex, width, dash) {
    return '<line x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '" stroke-width="' + width + '" ' + (dash ? 'stroke-dasharray="' + dash + '" ' : "") + ink("stroke", hex) + "/>";
  }
  function dot(x, y, r, hex) { return '<circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="' + r + '" ' + ink("fill", hex) + "/>"; }
  function hem(ph, e) { return (HEM - 3 * S * ph - e) / S; }
  function mag(ph, e) { return (MAG - 4 * S * ph - e) / (1.5 * S); }
  function black(ph, e) { return e < TURN - S * ph; }
  function log(ph, e) { return black(ph, e) ? mag(ph, e) : hem(ph, e); }
  function px(e) { return X0 + (X1 - X0) * (e + 0.5) / 0.8; }
  function py(q) { return Y0 + (Y1 - Y0) * (q + 9) / 9; }
  var SUP = { "-": "⁻", "0": "⁰", "1": "¹", "2": "²", "3": "³", "4": "⁴", "5": "⁵", "6": "⁶", "7": "⁷", "8": "⁸", "9": "⁹" };
  function ten(k) { return k === 0 ? "1" : "10" + String(k).split("").map(function (a) { return SUP[a]; }).join(""); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = log(v.pH, v.E);
      return { lg: q, mg: 55845 * Math.pow(10, q),
        say: v.E < -S * v.pH ? "gas" : q > -1 ? "beyond" : q < -7 ? "none" : black(v.pH, v.E) ? "black" : "red" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [BG], hex = black(v.pH, v.E) ? "#3F3F46" : "#B4442B", e, d = [], q, zero = -S * v.pH, x = px(v.E), y;
      [0, -3, -6, -9].forEach(function (k) {
        out.push(line(X0, py(k), X1, py(k), "#9CA3AF", k === -9 ? 1 : 0.5), text("num", X0 - 6, py(k) + 4, ten(k), "end"));
      });
      out.push(line(X0, Y0, X0, Y1 - 6, "#1a1a1a", 1));
      [-0.4, -0.2, 0, 0.2].forEach(function (k) { out.push(line(px(k), Y0, px(k), Y0 + 4, "#1a1a1a", 1), text("num", px(k), Y0 + 17, t.num(k, 1))); });
      out.push(text("lab", X0 + 4, 13, vi ? "sắt tan, mol/L" : "dissolved iron, mol/L", "start"), text("lab", px(-0.1), Y0 + 34, vi ? "thế so với SHE, V" : "potential against SHE, V"));
      if (zero > -0.5) out.push(line(px(zero), Y0, px(zero), Y1, "#2B6CB0", 1, "4 3"), text("lab", px(zero) - 5, Y1 + 10, "H₂", "end", "#2B6CB0"));
      for (e = -0.5; e <= 0.3001; e += 0.005) {
        q = log(v.pH, e);
        if (q <= 0 && q >= -9) d.push((d.length ? "L" : "M") + f1(px(e)) + "," + f1(py(q)));
      }
      if (d.length > 1) out.push('<path fill="none" stroke-width="2.2" d="' + d.join(" ") + '" ' + ink("stroke", "#6B7280") + "/>");
      y = py(Math.max(-9, Math.min(0, m.lg)));
      out.push(line(x, Y0, x, y, hex, 1, "2 3"), dot(x, y, 5, hex));
      out.push(text("lab", X1, 44, (vi ? "chất rắn bền: " : "stable solid: ") + (black(v.pH, v.E) ? "magnetite" : "hematite"), "end", hex));
      return out.join("");
    },
  };
})());
