/* P2, chapter 11: a voltage, a Gibbs energy and log K on three scales that move together. */
chbFigure("volt-to-gibbs", (function () {
  var W = 420, H = 232, X0 = 24, X1 = 404, LO = -1.2, HI = 1.6, F = 96485.33212, L = 8.314462618 * 298.15 * Math.LN10;

  function x(e) { return X0 + (X1 - X0) * (e - LO) / (HI - LO); }
  function num(v, d) { return v.toFixed(d).replace("-", "\u2212"); }
  function text(cls, px, y, s, anchor) {
    return '<text class="' + cls + '" x="' + px.toFixed(1) + '" y="' + y + '" text-anchor="' + anchor + '">' + s + "</text>";
  }
  function line(x1, y1, x2, y2, w, o) {
    return '<line x1="' + x1.toFixed(1) + '" y1="' + y1 + '" x2="' + x2.toFixed(1) + '" y2="' + y2 + '" stroke="currentColor" stroke-width="' + w + '" stroke-opacity="' + (o || 1) + '"/>';
  }
  function step(range) {
    var p = Math.pow(10, Math.floor(Math.log(range / 8) / Math.LN10)), r = range / 8 / p;
    return p * (r > 5 ? 10 : r > 2 ? 5 : r > 1 ? 2 : 1);
  }
  // one scale: `per` is its value for one volt
  function scale(y, per, name, digits) {
    var out = [line(X0, y, X1, y, 1.2), text("lab", X0, y - 9, name, "start")], s = step(Math.abs(per) * (HI - LO)), i, e;
    for (i = -40; i <= 40; i++) {
      e = i * s / per;
      if (e < LO - 1e-9 || e > HI + 1e-9) continue;
      out.push(line(x(e), y - 4, x(e), y + 4, 1), text("num", x(e), y + 16, i === 0 ? "0" : num(i * s, digits), "middle"));
    }
    return out.join("");
  }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = -v.z * F * v.volt / 1000, k = v.z * F * v.volt / L;
      return { gibbs: Math.round(g * 100) / 100 + 0, logk: Math.round(k * 100) / 100 + 0,
        say: v.z === 2 && Math.abs(v.volt - 1.1) < 1e-6 ? "start" : k > 3 ? "far" : k < -3 ? "back" : "between" };
    },
    draw: function (v, m, t) {
      var px = x(v.volt), vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push(line(x(0), 68, x(0), 112, 0.8, 0.45), line(x(0), 138, x(0), 182, 0.8, 0.45));
      out.push(scale(48, 1, vi ? "điện áp, V" : "voltage, V", 1));
      out.push(scale(118, -v.z * F / 1000, vi ? "năng lượng Gibbs, kJ/mol" : "Gibbs energy, kJ/mol", 0));
      out.push(scale(188, v.z * F / L, "log K", 0));
      out.push(line(px, 26, px, 48, 2.4), line(px, 68, px, 118, 2.4), line(px, 138, px, 188, 2.4));    // clear of the numbers
      [48, 118, 188].forEach(function (y) { out.push('<circle cx="' + px.toFixed(1) + '" cy="' + y + '" r="4.5" fill="currentColor"/>'); });
      out.push(text("lab", px, 20, num(v.volt, 2) + " V", px > 380 ? "end" : px < 40 ? "start" : "middle"));
      out.push(text("lab", X0, 224, vi ? "ở lại như cũ" : "stays as it is", "start"), text("lab", X1, 224, vi ? "chạy đến cùng" : "runs to the end", "end"));
      return decimals(out.join(""), t);
    },
  };
})());
