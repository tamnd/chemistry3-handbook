/* Q2, chapter 8: the gain of a ball of 181 pm in a smooth liquid, against the relative permittivity. See figure.yaml.
   The still twin is figs/Q2/q2-08-gain-against-epsilon.py. */
chbFigure("gain-against-epsilon", (function () {
  var W = 440, H = 270, X0 = 180, X1 = 428, Y0 = 226, HIGH = 190, FULL = 138935.458 / 362;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor) {
    return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(x1, y1, x2, y2, paint, more) {
    return "<line " + paint + ' x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"' + (more || "") + "/>";
  }
  function X(e) { return X0 + (X1 - X0) * (e - 1) / 79; }
  function Y(g) { return Y0 - HIGH * g / 400; }
  function gain(e) { return FULL * (1 - 1 / e); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var say = v.eps === 1 ? "empty" : v.eps <= 10 ? "steep" : "flat";
      return { gain: gain(v.eps), share: 100 * (1 - 1 / v.eps), say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, e, d = "";
      var cx = 78, cy = 120, blue = 0.35 * m.share / 100;
      out.push('<rect fill="#3B82F6" fill-opacity="' + blue.toFixed(3) + '" x="6" y="48" width="144" height="144"/>');
      for (k = 0; k < 16; k++) {
        var a = Math.PI * k / 8;
        out.push(line(cx + 26 * Math.cos(a), cy + 26 * Math.sin(a), cx + 68 * Math.cos(a), cy + 68 * Math.sin(a), ink("stroke", "#BE123C"), ' stroke-width="2.4" stroke-opacity="' + (1 / v.eps).toFixed(3) + '"'));
      }
      out.push("<circle " + ink("fill", "#BE123C") + ' fill-opacity="0.35" cx="' + cx + '" cy="' + cy + '" r="26"/>');
      out.push(line(cx - 7, cy, cx + 7, cy, 'stroke="currentColor"', ' stroke-width="2"'));
      out.push(text(cx, 212, vi ? "điện trường: nhạt là yếu" : "the field: pale is weak"));
      for (k = 0; k <= 400; k += 100) {
        out.push(line(X0, Y(k), X1, Y(k), 'stroke="currentColor"', ' stroke-opacity="' + (k ? 0.15 : 0.9) + '"'));
        out.push(text(X0 - 5, Y(k) + 4, t.num(k, 0), "end"));
      }
      [1, 20, 40, 60, 80].forEach(function (x) { out.push(text(X(x), Y0 + 16, t.num(x, 0))); });
      for (e = 1; e <= 80; e += e < 10 ? 0.25 : 2.5) d += (d ? "L" : "M") + X(e).toFixed(1) + " " + Y(gain(e)).toFixed(1);
      out.push("<path " + ink("stroke", "#1D4ED8") + ' fill="none" stroke-width="2" d="' + d + '"/>');
      out.push(line(X0, Y(FULL), X1, Y(FULL), 'stroke="currentColor"', ' stroke-opacity="0.6" stroke-dasharray="5 4"'));
      out.push(line(X(v.eps), Y0, X(v.eps), Y(m.gain), ink("stroke", "#1D4ED8"), ' stroke-width="1.2" stroke-dasharray="3 3"'));
      out.push("<circle " + ink("fill", "#1D4ED8") + ' cx="' + X(v.eps).toFixed(1) + '" cy="' + Y(m.gain).toFixed(1) + '" r="6"/>');
      out.push(text(X0 - 20, 20, vi ? "độ lợi, kJ/mol" : "gain, kJ/mol", "start"));
      out.push(text((X0 + X1) / 2, Y0 + 36, vi ? "hằng số điện môi tương đối" : "relative permittivity"));
      return out.join("");
    },
  };
})());
