/* O3, chapter 10: one cation, one partner, and the half-life on a ruler of times. See figure.yaml. */
chbFigure("pick-a-pair", (function () {
  var W = 470, H = 250, X0 = 26, X1 = 444, YR = 178, LOW = -10, HIGH = 11, BLUE = "#1D4ED8", BROWN = "#B45309", GREY = "#6B7280", YEAR = 3.156e7;
  var E = [5.47, 3.63, 0.0, -1.36, -4.72, -5.53];
  var ENDS = [["H"], ["CH₃"], ["OCH₃"], ["ring with O", "vòng có O"], ["N(C₆H₅)₂"], ["morpholine"]];
  var PARTNERS = [
    {"n": -2.44, "s": 1.09, "free": 1, "en": ["(Z)-but-2-ene", "in dichloromethane"], "vi": ["(Z)-but-2-ene", "trong dichloromethane"]},
    {"n": 0.78, "s": 0.95, "free": 1, "en": ["styrene", "in dichloromethane"], "vi": ["styrene", "trong dichloromethane"]},
    {"n": 2.82, "s": 0.9, "free": 1, "en": ["methylenecyclopentane", "in dichloromethane"], "vi": ["methylenecyclopentane", "trong dichloromethane"]},
    {"n": 5.2, "s": 0.89, "free": 0, "en": ["water", "it is the liquid itself"], "vi": ["nước", "chính là chất lỏng"]},
    {"n": 6.68, "s": 0.85, "free": 0, "en": ["80 % ethanol", "it is the liquid itself"], "vi": ["ethanol 80 %", "chính là chất lỏng"]},
    {"n": 13.0, "s": 0.6, "free": 1, "en": ["chloride ion", "in 80 % ethanol"], "vi": ["ion chloride", "trong ethanol 80 %"]},
    {"n": 13.33, "s": 0.56, "free": 1, "en": ["propan-1-amine", "in water"], "vi": ["propan-1-amine", "trong nước"]}];
  var MARKS = [[YEAR, "1 year", "1 năm"], [86400, "1 day", "1 ngày"], [60, "1 min", "1 phút"], [1e-3, "1 ms", "1 ms"], [1e-6, "1 µs", "1 µs"], [1e-9, "1 ns", "1 ns"]];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function stroke(x1, y1, x2, y2, hex, w, dash) {
    return '<line x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" stroke-width="' + w + '" ' + (dash ? 'stroke-dasharray="4 3" ' : "") +
      ink("stroke", hex) + "/>";
  }
  function px(lg) { return X0 + (X1 - X0) * (Math.min(HIGH, Math.max(LOW, lg)) - LOW) / (HIGH - LOW); }
  function clock(s, t) {
    var u = [[1e-9, 1e-12, "ps"], [1e-6, 1e-9, "ns"], [1e-3, 1e-6, "µs"], [0.1, 1e-3, "ms"], [60, 1, "s"], [3600, 60, "min", "phút"], [172800, 3600, "h", "giờ"], [3 * YEAR, 86400, "days", "ngày"],
      [Infinity, YEAR, "years", "năm"]], k = 0, x;
    while (s >= u[k][0]) k++;
    x = Number((s / u[k][1]).toPrecision(2));
    return t.num(x, x >= 9.95 ? 0 : x >= 0.995 ? 1 : 2) + " " + (t.lang === "vi" && u[k][3] || u[k][2]);
  }
  function hexagon(x, y) {
    var p = [], k;
    for (k = 0; k < 6; k++) p.push((x + 17 * Math.sin(k * Math.PI / 3)).toFixed(1) + "," + (y - 17 * Math.cos(k * Math.PI / 3)).toFixed(1));
    return '<polygon class="stick" fill="none" style="stroke-width:1.7" points="' + p.join(" ") + '"/><circle class="stick" fill="none" style="stroke-width:1.3" r="10" cx="' + x + '" cy="' + y + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = PARTNERS[v.partner - 1], a = p.n + E[v.cation - 1], lg = p.s * a, s = Math.LN2 / Math.pow(10, lg);
      return { sum: a, lgk: lg, say: lg >= 9 && p.free ? "limit" : s < 1 ? "once" : s < 172800 ? "wait" : "never" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", p = PARTNERS[v.partner - 1], w = vi ? p.vi : p.en, e = ENDS[v.cation - 1], s = Math.LN2 / Math.pow(10, m.lgk), x = px(m.lgk);
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], end = vi && e[1] || e[0];
      out.push(text("lab", 105, 40, w[0], "middle", ' style="font-weight:600;fill:color-mix(in srgb, ' + BLUE + ' 78%, var(--ink, #1a1a1a))"'), text("lab", 105, 60, w[1]));
      out.push(text("num", 105, 82, "N = " + t.num(p.n, 2) + ",  s = " + t.num(p.s, 2)));
      out.push(text("lab", 222, 50, "+"));
      out.push(hexagon(305, 34), hexagon(365, 34), stroke(319.7, 42.5, 331, 50, "#1F2328", 1.7), stroke(350.3, 42.5, 339, 50, "#1F2328", 1.7), text("lab", 335, 60, "C"), text("lab", 347, 53, "+"),
        text("lab", 335, 76, "H"));
      out.push(text("num", 335, 98, end === "H" ? (vi ? "hai đầu: H và H" : "at the two ends: H and H") : (vi ? "ở hai đầu: " : "at both ends: ") + end), text("num", 335, 115, "E = " + t.num(E[v.cation - 1], 2)));
      out.push(stroke(X0, YR, X1, YR, GREY, 1.6));
      MARKS.forEach(function (k) {
        var a = px(Math.log(Math.LN2 / k[0]) / Math.LN10);
        out.push(stroke(a, YR, a, YR + 6, GREY, 1.4), text("num", a, YR + 20, vi ? k[2] : k[1]));
      });
      out.push(stroke(px(9.87), YR - 20, px(9.87), YR + 28, BROWN, 2), text("num", px(9.87) + 24, YR + 42, vi ? "giới hạn gặp nhau" : "limit of meeting", "end"));
      out.push('<circle r="7" cx="' + t.f2(x) + '" cy="' + YR + '" ' + ink("fill", BLUE) + "/>");
      out.push(text("lab", Math.min(370, Math.max(100, x)), YR - 28, m.say === "limit" ? (vi ? "phương trình không còn đúng" : "the equation does not hold here") :
        (vi ? "một nửa sau " : "half after ") + clock(s, t)));
      out.push(text("num", X0, 241, p.free ? (vi ? "chất phản ứng: 1 mol/L" : "the partner: 1 mol/L") : (vi ? "chất phản ứng là dung môi" : "the partner is the solvent"), "start"));
      return out.join("");
    },
  };
})());
