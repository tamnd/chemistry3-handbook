/* F3, chapter 1: the result 0.0770 +- 0.0006 mm on a piece of the line that gets shorter as the lens gets stronger. */
chbFigure("result-as-a-band", (function () {
  var W = 400, H = 130, MEAN = "#B3471B", X0 = 20, X1 = 380, Y0 = 84, VALUE = 0.077, U = 0.0006;

  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f(x) { return x.toFixed(2); }
  function text(c, x, y, s, anchor, colour) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '"' +
      (colour ? ' style="' + ink("fill", colour) + '"' : "") + ">" + s + "</text>";
  }
  function line(x1, y1, x2, y2, colour, more) {
    return '<line x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '" style="' + ink("stroke", colour) + '" ' + (more || "") + "/>";
  }
  function box(x1, y1, x2, y2, colour, opacity) {
    return '<rect x="' + f(x1) + '" y="' + f(y1) + '" width="' + f(x2 - x1) + '" height="' + f(y2 - y1) + '" style="' + ink("fill", colour) + ";fill-opacity:" + opacity + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var width = 0.1 / v.lens;
      return { width: width, share: 100 * 2 * U / width, say: v.lens < 5 ? "point" : v.lens < 20 ? "narrow" : "band" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      var a = Math.min(VALUE - m.width / 2, 0.1 - m.width), b, step, k, x, steps = [0.02, 0.01, 0.005, 0.002, 0.001, 0.0005], digits;
      if (a < 0) a = 0;
      b = a + m.width;
      step = steps[0];
      steps.forEach(function (s) { if (m.width / s <= 6) step = s; });
      digits = step >= 0.01 ? 2 : step >= 0.001 ? 3 : 4;
      function X(q) { return X0 + (X1 - X0) * (q - a) / (b - a); }
      out.push(box(Math.max(X0, X(VALUE - U)), Y0 - 34, Math.min(X1, X(VALUE + U)), Y0, MEAN, 0.4));
      out.push(line(X(VALUE), Y0 - 34, X(VALUE), Y0, MEAN, 'stroke-width="1.5"'));
      out.push(text("lab", X(VALUE), Y0 - 42, t.num(VALUE, 4) + " ± " + t.num(U, 4) + " mm", X(VALUE) > 300 ? "end" : "middle", MEAN));
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/>');
      for (k = Math.ceil(a / step - 1e-6); k * step <= b + 1e-9; k++) {
        x = X(k * step);
        out.push('<line class="tick" x1="' + f(x) + '" y1="' + Y0 + '" x2="' + f(x) + '" y2="' + (Y0 + 5) + '"/>');
        out.push(text("num", x, Y0 + 18, t.num(k * step, digits)));
      }
      out.push(text("lab", X1, Y0 + 37, vi ? "độ dày một tờ giấy (mm)" : "thickness of one sheet (mm)", "end"));
      return out.join("");
    },
  };
})());
