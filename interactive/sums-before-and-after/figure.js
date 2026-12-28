/* P10, chapter 1: the two sums of a decay as two rows of blocks, down the row from uranium-238 to lead-206; see figure.yaml. */
chbFigure("sums-before-and-after", (function () {
  var W = 430, H = 250, X0 = 66, X1 = 350, WAY = "abbaaaaabbabba";
  var NAME = { 82: "Pb", 83: "Bi", 84: "Po", 86: "Rn", 88: "Ra", 90: "Th", 91: "Pa", 92: "U" };
  var MOTHER = "#0F6868", DAUGHTER = "#C2410C", ALPHA = "#A16207", BETA = "#1D4ED8", GREY = "#6B7280";

  function mix(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a, size) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '"' + (size ? ' style="font-size:' + size + 'px"' : "") + ">" + s + "</text>";
  }
  function bar(x, y, w, look) { return '<rect x="' + x.toFixed(1) + '" y="' + y + '" width="' + w.toFixed(1) + '" height="20" ' + look + "/>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = 238, z = 92, na = 0, nb = 0, k, kind, a1 = a, z1 = z;
      for (k = 0; k < v.step; k += 1) {
        a1 = a;
        z1 = z;
        kind = WAY[k];
        if (kind === "a") { a -= 4; z -= 2; na += 1; } else { z += 1; nb += 1; }
      }
      return { a: a1, z: z1, a2: a, z2: z, alphas: na, betas: nb, name: NAME[z] + "-" + a,
        say: !v.show ? "ask" : v.step === 14 ? "last" : v.step === 3 ? "back" : kind === "a" ? "alpha" : "beta" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", isA = WAY[v.step - 1] === "a", hue = isA ? ALPHA : BETA, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push(text("lab", W / 2, 24, NAME[m.z] + "-" + m.a + " → " + (v.show ? m.name : "?") + " + " + (isA ? "α" : "β"), "middle", 17));
      [[70, vi ? "số khối" : "mass number", m.a, m.a2, isA ? 4 : 0], [166, vi ? "số điện tích" : "charge number", m.z, m.z2, isA ? 2 : -1]].forEach(function (r) {
        var y = r[0], s = (X1 - X0) / r[2], end = X0 + s * r[3];
        out.push(text("lab", X0, y - 10, r[1], "start"), text("num", 6, y + 14, vi ? "trước" : "before", "start"), text("num", 6, y + 40, vi ? "sau" : "after", "start"));
        out.push(bar(X0, y, X1 - X0, mix("fill", MOTHER)), text("lab", X1 + 10, y + 15, NAME[m.z] + ", " + r[2], "start"));
        if (v.show) {
          out.push(bar(X0, y + 26, end - X0, 'fill="none" stroke-width="2" ' + mix("stroke", DAUGHTER)), text("lab", X0 + 12, y + 41, NAME[m.z2] + ", " + r[3], "start"));
          if (r[4] > 0) out.push(bar(end, y + 26, X1 - end, mix("fill", ALPHA)));
          if (r[4] < 0) {
            out.push('<line stroke-width="2.6" ' + mix("stroke", BETA) + ' x1="' + end.toFixed(1) + '" x2="' + X1 + '" y1="' + (y + 54) + '" y2="' + (y + 54) + '"/>');
            out.push(text("lab", end + 7, y + 58, "\u22121", "start"));
          }
          if (r[4] >= 0) out.push(text("lab", X1 + 10, y + 41, "+ " + r[4], "start"));
        } else {
          out.push(text("lab", X0 + 12, y + 41, "?", "start"));
        }
        out.push('<line stroke-dasharray="4 3" ' + mix("stroke", GREY) + ' x1="' + X1 + '" x2="' + X1 + '" y1="' + (y - 5) + '" y2="' + (y + 60) + '"/>');
      });
      return out.join("");
    },
  };
})());
