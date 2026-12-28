/* E4, chapter 6: the slope of a line is the entropy over the volume. The entropy stays at 57 J/K, the value of the exchange of iron and
   magnesium in the chapter; the reader chooses the volume. The still twin is in figs/E4/e4-06-slopes.py. */
chbFigure("steep-or-flat", (function () {
  var W = 430, H = 270, X0 = 44, X1 = 260, Y0 = 222, Y1 = 30, S = 57;
  var HEX = { steep: "#7C5A3A", between: "#57606B", flat: "#B4442B" };
  var BG = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
  function f1(q) { return q.toFixed(1); }
  function ink(kind, hex) { return 'style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, at, hex) {
    return '<text class="' + c + '" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (at || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function line(x1, y1, x2, y2, hex, width) {
    return '<line x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '" stroke-width="' + width + '" ' + ink("stroke", hex) + "/>";
  }
  function px(c) { return X0 + (X1 - X0) * (c - 550) / 200; }
  function py(p) { return Y0 + (Y1 - Y0) * p / 1.5; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = S / v.V;
      return { slope: s, dT: 100 / s, dP: s / 100, say: s > 10 ? "steep" : s < 2.5 ? "flat" : "between" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [BG], s = m.slope / 1000, p0 = 0.9;
      [0, 0.5, 1, 1.5].forEach(function (k) { out.push(line(X0, py(k), X1, py(k), "#9CA3AF", 0.5), text("num", X0 - 5, py(k) + 4, t.num(k, 1), "end")); });
      out.push(line(X0, Y0, X1, Y0, "#1a1a1a", 1), line(X0, Y0, X0, Y1 - 4, "#1a1a1a", 1));
      [550, 600, 650, 700, 750].forEach(function (k) { out.push(line(px(k), Y0, px(k), Y0 + 4, "#1a1a1a", 1), text("num", px(k), Y0 + 17, t.num(k, 0))); });
      out.push(text("lab", X0, 14, vi ? "áp suất, GPa" : "pressure, GPa", "start"), text("lab", (X0 + X1) / 2, Y0 + 36, vi ? "nhiệt độ, °C" : "temperature, °C"));
      /* the two ends of the line inside the frame */
      var a = Math.max(-100, -p0 / s), b = Math.min(100, (1.5 - p0) / s);
      out.push(line(px(650 + a), py(p0 + s * a), px(650 + b), py(p0 + s * b), HEX[m.say], 2.6));
      out.push('<circle cx="' + f1(px(650)) + '" cy="' + f1(py(p0)) + '" r="4.5" stroke-width="2" ' + 'style="fill:var(--paper, #ffffff);stroke:var(--ink, #1a1a1a)"/>');
      out.push(text("num", 280, 56, "ΔS = " + t.num(S, 0) + " J/K", "start"), text("num", 280, 80, "ΔV = " + t.num(v.V, 0) + " cm³", "start"));
      var name = vi ? { steep: "nhiệt kế", between: "ở giữa", flat: "áp kế" } : { steep: "thermometer", between: "in between", flat: "pressure gauge" };
      out.push(text("lab", 280, 116, name[m.say], "start", HEX[m.say]));
      return out.join("");
    },
  };
})());
