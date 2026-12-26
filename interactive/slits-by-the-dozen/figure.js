/* A3, chapter 4: N slits in step, and how narrow the lines of two colours are; see figure.yaml. */
chbFigure("slits-by-the-dozen", (function () {
  var W = 460, H = 270, X0 = 34, X1 = 440, Y0 = 212, Y1 = 48, LOW = 8, HIGH = 24, SPACING = 2000, FIRST = 550, GREEN = "#15803D", ORANGE = "#C2410C";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }

  /* The brightness of N narrow slits against its highest value, in the direction of the angle, in degrees. */
  function bright(n, nm, degrees) {
    var half = Math.PI * SPACING * Math.sin(degrees * Math.PI / 180) / nm, below = Math.sin(half);
    return Math.abs(below) < 1e-7 ? 1 : Math.pow(Math.sin(n * half) / (n * below), 2);
  }
  function px(degrees) { return X0 + (X1 - X0) * (degrees - LOW) / (HIGH - LOW); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var smallest = FIRST / v.slits;
      return { smallest: smallest, apart: v.second - FIRST, say: v.second - FIRST >= smallest ? "two" : "one" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k;
      function top(nm) { return Math.asin(nm / SPACING) * 180 / Math.PI; }
      function curve(nm, hex, dash) {
        var d = "", i, a;
        for (i = 0; i <= 800; i += 1) { a = LOW + (HIGH - LOW) * i / 800; d += (i ? "L" : "M") + t.f2(px(a)) + " " + t.f2(Y0 - (Y0 - Y1) * bright(v.slits, nm, a)); }
        return '<path fill="none" stroke-width="2"' + (dash ? ' stroke-dasharray="5 3"' : "") + " " + ink("stroke", hex) + ' d="' + d + '"/>';
      }
      out += line("axis", X0, Y0, X1, Y0);
      for (k = 8; k <= 24; k += 4) out += line("tick", px(k), Y0, px(k), Y0 + 4) + text("num", px(k), Y0 + 17, t.num(k, 0) + "°");
      out += curve(FIRST, GREEN, false) + curve(v.second, ORANGE, true);
      out += text("num", px(top(FIRST)) - 5, 40, FIRST + " nm", "end") + text("num", px(top(v.second)) + 5, 40, t.num(v.second, 0) + " nm", "start");
      out += text("num", X0, 18, vi ? "độ sáng, điểm cao nhất là 1" : "brightness, highest point 1", "start") + text("num", X1, 18, t.num(v.slits, 0) + (vi ? " khe" : " slits"), "end");
      return out + text("num", X0, 262, vi ? "liền: 550 nm; đứt: màu của bạn" : "solid: 550 nm; broken: your colour", "start") + text("num", X1, 262, vi ? "hướng" : "direction", "end");
    },
  };
})());
