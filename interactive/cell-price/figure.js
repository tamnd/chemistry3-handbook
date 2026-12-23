/* P3, chapter 14: what 1 mol of ATP pays at 37 °C, against the ratio of ATP to ADP, from the standard value of 31 kJ/mol. The reader moves
   the ratio, down to the balance and past it, and the phosphate. The still twin is figs/P3/p3-14-cell-price.py. */
chbFigure("cell-price", (function () {
  var W = 430, H = 262, X0 = 40, X1 = 396, Y0 = 226, Y1 = 22, LOW = -20, TOP = 80, RT = 0.008314463 * 310.15, STANDARD = 31;
  var BLUE = "#1D4ED8", GREEN = "#0F6868", GREY = "#6B7280";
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
  function px(d) { return X0 + (X1 - X0) * (d + 8) / 12; }
  function py(q) { return Y0 - (Y0 - Y1) * (q - LOW) / (TOP - LOW); }
  function pays(d, mm) { return STANDARD + RT * (d * Math.LN10 - Math.log(mm / 1000)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = pays(v.d, v.P);
      return { more: p - STANDARD, pays: p, say: p < -1 ? "back" : p < 1 ? "rest" : p < STANDARD ? "tired" : p < 45 ? "standard" : p < 65 ? "alive" : "beyond" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [BG], x = px(v.d);
      out.push('<rect x="' + X0 + '" y="' + f1(py(65)) + '" width="' + (X1 - X0) + '" height="' + f1(py(45) - py(65)) + '" opacity="0.14" ' + ink("fill", GREEN) + "/>");
      out.push(text("lab", X0 + 8, py(53), vi ? "tế bào sống" : "living cells", "start", GREEN));
      out.push(line(X0, Y0, X1 + 6, Y0, "#1a1a1a", 1), line(X0, Y0, X0, Y1 - 4, "#1a1a1a", 1), line(X0, py(0), X1, py(0), GREY, 0.9), line(X0, py(STANDARD), X1, py(STANDARD), GREY, 1, "5 4"));
      [-20, 0, 20, 40, 60, 80].forEach(function (q) { out.push(text("num", X0 - 5, py(q) + 4, t.num(q, 0), "end")); });
      [[-8, "10⁻⁸"], [-6, "10⁻⁶"], [-4, "10⁻⁴"], [-2, "10⁻²"], [0, "1"], [2, "10²"], [4, "10⁴"]].forEach(function (q) { out.push(text("num", px(q[0]), Y0 + 15, q[1])); });
      out.push(text("lab", X0 + 6, 13, vi ? "−ΔG′, kJ/mol" : "−ΔG′, kJ/mol", "start"), text("lab", px(-2), Y0 + 31, vi ? "tỉ số ATP trên ADP" : "ratio of ATP to ADP"));
      out.push(text("lab", X0 + 8, py(STANDARD) - 5, vi ? "giá trị chuẩn, 31" : "standard value, 31", "start", GREY), text("lab", X1, py(0) + 14, vi ? "cân bằng, 0" : "balance, 0", "end", GREY));
      var many = Math.pow(10, Math.abs(v.d)), e = Math.floor(Math.log(many) / Math.LN10 + 1e-9), said = many < 1000 ? t.num(many, many < 20 && v.d !== 0 ? 1 : 0) : t.num(many / Math.pow(10, e), 1) + " × 10" + "⁰¹²³⁴⁵⁶⁷⁸".charAt(e);
      out.push(text("num", X1, 13, v.d < 0 ? "1 ATP : " + said + " ADP" : said + " ATP : 1 ADP", "end", BLUE));
      out.push(line(px(-8), py(pays(-8, v.P)), px(4), py(pays(4, v.P)), BLUE, 2.2));
      out.push(line(x, py(0), x, py(m.pays), BLUE, 7), dot(x, py(m.pays), 5, BLUE));
      return out.join("");
    },
  };
})());
