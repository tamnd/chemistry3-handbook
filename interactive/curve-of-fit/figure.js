/* E4, chapter 3: the share of a guest against its radius, from the energy of the misfit. See figure.yaml. */
chbFigure("curve-of-fit", (function () {
  var W = 440, H = 280, R0 = 72, LEFT = 58, RIGHT = 425, TOP = 34, LOW = 232;
  var IONS = [["Ni", 69, -14, 18], ["Fe", 78, 3, -9], ["Mn", 83, 9, -6], ["Ca", 100, 9, -5], ["Sr", 118, 9, -4], ["Ba", 135, -22, 14]];
  function power(r, e, c) {
    var bracket = (R0 / 2 * (r - R0) * (r - R0) + Math.pow(r - R0, 3) / 3) * 1e-36;
    return -4 * Math.PI * e * 1e9 * 6.02214076e23 * bracket / (8.314462618 * (c + 273.15)) / Math.LN10;
  }
  function X(r) { return LEFT + (r - 40) / 100 * (RIGHT - LEFT); }
  function Y(p) { return TOP - p / 12 * (LOW - TOP); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var now = v.stiff / (v.celsius + 273.15) / (150 / 1573.15);
      return { fe: 100 * Math.pow(10, power(78, v.stiff, v.celsius)), ca: 100 * Math.pow(10, power(100, v.stiff, v.celsius)), sr: power(118, v.stiff, v.celsius),
        say: v.stiff === 150 && v.celsius === 1300 ? "start" : now > 1.03 ? "strict" : now < 0.97 ? "loose" : "same" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, ink = 'style="stroke:var(--ink, #1a1a1a)"';
      function word(x, y, s, anchor) { return '<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="' + (anchor || "start") + '">' + s + "</text>"; }
      function curve(e, c, color, width, dash) {
        var d = [], r, p;
        for (r = 40; r <= 140; r += 0.5) { p = power(r, e, c); if (p >= -12) d.push(t.f2(X(r)) + "," + t.f2(Y(p))); }
        return '<polyline points="' + d.join(" ") + '" fill="none" stroke="' + color + '" stroke-width="' + width + '"' + (dash ? ' stroke-dasharray="' + dash + '"' : "") + "/>";
      }
      for (k = 0; k >= -12; k -= 2) {
        out.push('<line x1="' + LEFT + '" y1="' + t.f2(Y(k)) + '" x2="' + RIGHT + '" y2="' + t.f2(Y(k)) + '" stroke="#9CA3AF" stroke-width="0.5"/>');
        out.push(word(LEFT - 7, Y(k) + 4, k === 0 ? "1" : '10<tspan dy="-5" font-size="80%">\u2212' + (-k) + "</tspan>", "end"));
      }
      for (k = 40; k <= 140; k += 20) out.push('<line x1="' + t.f2(X(k)) + '" y1="' + LOW + '" x2="' + t.f2(X(k)) + '" y2="' + (LOW + 4) + '" ' + ink + "/>" + word(X(k), LOW + 18, k, "middle"));
      out.push('<line x1="' + LEFT + '" y1="' + LOW + '" x2="' + RIGHT + '" y2="' + LOW + '" ' + ink + ' stroke-width="1.1"/>');
      out.push(word(6, 15, vi ? "phần đi vào, mô hình" : "share that enters, model"), word((LEFT + RIGHT) / 2, LOW + 38, vi ? "bán kính của khách, pm" : "radius of the guest, pm", "middle"));
      out.push(curve(150, 1300, "#9CA3AF", 1.6, "5 4"), curve(v.stiff, v.celsius, "#4D7C0F", 2.6));
      IONS.forEach(function (d) {
        var p = power(d[1], v.stiff, v.celsius);
        if (p < -11.7) return;
        out.push('<circle cx="' + t.f2(X(d[1])) + '" cy="' + t.f2(Y(p)) + '" r="4" fill="#ffffff" stroke="#1a1a1a" stroke-width="1.6"/>' + word(X(d[1]) + d[2], Y(p) + d[3], d[0]));
      });
      return out.join("");
    }
  };
})());
