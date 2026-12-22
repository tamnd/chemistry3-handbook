/* F3, chapter 1: a scale that rounds to whole grams. The mass slides, and the display jumps halfway between two marks. */
chbFigure("scale-through-a-lens", (function () {
  var W = 400, H = 170, READ = "#4C7391", MEAN = "#B3471B", X0 = 20, X1 = 380, Y0 = 118;

  function X(m) { return X0 + (X1 - X0) * (m - 7) / 2; }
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
      var shown = Math.floor(v.m + 0.5 + 1e-9), error = shown - v.m, size = Math.abs(error);
      return { shown: shown, error: error, say: size > 0.45 ? "edge" : size > 0.2887 ? "far" : "near" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k, long;
      [[7, 7.5, 7], [7.5, 8.5, 8], [8.5, 9, 9]].forEach(function (p) {
        out.push(box(X(p[0]) + 1, Y0 - 24, X(p[1]) - 1, Y0, READ, p[2] === m.shown ? 0.5 : 0.15));
        out.push(text("num", (X(p[0]) + X(p[1])) / 2, Y0 - 8, p[2] + " g"));
      });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/>');
      for (k = 0; k <= 20; k++) {
        long = k % 5 === 0;
        out.push('<line class="tick" x1="' + f(X(7 + k / 10)) + '" y1="' + Y0 + '" x2="' + f(X(7 + k / 10)) + '" y2="' + (Y0 + (long ? 7 : 4)) + '"/>');
        if (long) out.push(text("num", X(7 + k / 10), Y0 + 19, t.num(7 + k / 10, 1)));
      }
      out.push(text("lab", X1, Y0 + 38, vi ? "khối lượng (g)" : "mass (g)", "end"));
      out.push(line(X(v.m), Y0 - 34, X(v.m), Y0, MEAN, 'stroke-width="2.5"'));
      out.push(text("lab", X(v.m), Y0 - 40, t.num(v.m, 2) + " g", v.m < 7.2 ? "start" : v.m > 8.8 ? "end" : "middle", MEAN));
      out.push('<rect x="150" y="12" width="100" height="38" rx="5" fill="none" stroke-width="1.5" style="' + ink("stroke", READ) + '"/>');
      out.push('<text x="200" y="38" text-anchor="middle" font-size="20" style="' + ink("fill", READ) + '">' + m.shown + " g</text>");
      return out.join("");
    },
  };
})());
