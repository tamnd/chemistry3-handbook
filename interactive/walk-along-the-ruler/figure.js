/* P4, chapter 13: five methods over a ruler of times, and a place on it that the reader moves. See figure.yaml. The colours are those of the
   volume (figs/P4/_p4.py). */
chbFigure("walk-along-the-ruler", (function () {

  var W = 460, H = 262;
  var BARS = [["hand and clock", "tay và đồng hồ", 0.5, 6, "#0F6868"], ["stopped flow", "dòng chảy dừng", -3, 2, "#1D4ED8"], ["jump", "cú nhảy", -6.5, 0, "#BE123C"],
    ["two flashes of a lamp", "hai chớp đèn", -5, 0, "#86198F"], ["two flashes and a mirror", "hai chớp sáng và gương", -14, -9, "#B7791F"]];
  var NAMES = { "-15": "1 fs", "-12": "1 ps", "-9": "1 ns", "-6": "1 µs", "-3": "1 ms", "0": "1 s" };
  // times of single reactions in s: a bond, sodium iodide out and back, partners with 1 mmol/L, the ions of water, N2O5 at 100, 25 and 0 °C
  var MARKS = [2e-13, 1e-12, 1.35e-7, 3.6e-5, 4.5, 2.0e4, 8.8e5];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }

  function X(e) { return 24 + 20.4 * (e + 14); }
  function near(e) { return e <= -13 ? "bond" : e <= -11 ? "packet" : e <= -6 ? "meet" : e <= -4 ? "ions" : e <= 0 ? "jets" : "gas"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { methods: BARS.filter(function (b) { return b[2] <= v.e && v.e <= b[3]; }).length, start: 1000 / (7.4e9 * Math.pow(10, v.e)), say: near(v.e) };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", i, x = X(v.e);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<line x1="' + t.f2(x) + '" x2="' + t.f2(x) + '" y1="16" y2="216" stroke-width="14" stroke-opacity="0.18" ' + ink("stroke", "#86198F") + "/>");
      out.push(line("axis", X(-14), 216, X(6) + 12, 216));
      for (i = -14; i <= 6; i++) { out.push(line("axis", X(i), 216, X(i), i % 3 === 0 ? 209 : 212)); }
      for (i = -12; i <= 0; i += 3) { out.push(text("num", X(i), 231, NAMES[String(i)])); }
      out.push(text("num", X(3), 231, vi ? "17 phút" : "17 min"), text("num", X(6), 231, vi ? "12 ngày" : "12 days"));
      BARS.forEach(function (b, k) {
        var y = 24 + 34 * k, on = b[2] <= v.e && v.e <= b[3], last = k === 4;
        out.push('<rect x="' + t.f2(X(b[2])) + '" y="' + y + '" width="' + t.f2(X(b[3]) - X(b[2])) + '" height="18" rx="4" fill-opacity="' + (on ? 0.85 : 0.25) + '" ' + ink("fill", b[4]) + "/>");
        out.push(text("lab", last ? X(b[3]) + 9 : X(b[2]) - 9, y + 13, b[vi ? 1 : 0], last ? "start" : "end"));
      });
      MARKS.forEach(function (s) {
        var e = Math.log(s) / Math.LN10;
        out.push('<circle r="' + (Math.abs(e - v.e) <= 0.6 ? 4.6 : 2.8) + '" cx="' + t.f2(X(e)) + '" cy="200" ' + ink("fill", "#86198F") + "/>");
      });
      out.push(text("lab", 24, 252, vi ? "Mỗi chấm là một phản ứng, mỗi vạch là 10 lần" : "Each dot is a reaction, each mark is a factor of ten", "start"));
      return out.join("");
    },
  };
})());
