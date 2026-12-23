/* A1, chapter 8: the titration curve of two pairs with one electron each, for any distance between the pairs; see figure.yaml. */
chbFigure("jump-by-distance", (function () {
  var W = 420, H = 260, X0 = 48, X1 = 400, Y0 = 222, YU = 138, STEP = 0.05916, END = 50, LOW = "#1D4ED8", HIGH = "#B45309", LEAP = "#86198F", GREY = "#374151";

  /* the potential above the lower pair, from: electrons given are electrons taken, found by halving */
  function volts(v, d) {
    var a = -1.5, b = d + 1.5, x = v / END, m, k;
    for (k = 0; k < 80; k++) {
      m = (a + b) / 2;
      if (1 / (1 + Math.pow(10, -m / STEP)) < x / (1 + Math.pow(10, (m - d) / STEP))) a = m;
      else b = m;
    }
    return (a + b) / 2;
  }
  function px(v) { return X0 + (X1 - X0) * v / 100; }
  function py(e) { return Y0 - 26 - YU * e; }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function line(a, b, c, d, colour, w, dash) {
    return '<line x1="' + a.toFixed(1) + '" y1="' + b.toFixed(1) + '" x2="' + c.toFixed(1) + '" y2="' + d.toFixed(1) + '" stroke-width="' + w + '"' + (dash ? ' stroke-dasharray="6 4"' : "") + ' style="' + ink("stroke", colour) + '"/>';
  }
  function word(x, y, s, colour, side) {
    return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '" style="' + ink("fill", colour) + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var leap = volts(50.1, v.apart) - volts(49.9, v.apart);
      return { leap: leap, middle: volts(END, v.apart), say: leap > 0.2 ? "cliff" : leap > 0.05 ? "step" : "slope" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", pts = [], k, x;
      for (k = 0; k <= 5; k++) out.push(line(X0 - 4, py(0.2 * k), X0, py(0.2 * k), GREY, 1), word(X0 - 8, py(0.2 * k) + 5, t.num(0.2 * k, 1), GREY, "end"));
      for (k = 0; k <= 100; k += 25) out.push(line(px(k), Y0, px(k), Y0 + 4, GREY, 1), word(px(k), Y0 + 18, k, GREY));
      out.push(line(X0, Y0, X1, Y0, GREY, 1.2), line(X0, Y0, X0, 20, GREY, 1.2));
      out.push(line(X0, py(0), X1, py(0), LOW, 1.6, true), line(X0, py(v.apart), X1, py(v.apart), HIGH, 1.6, true));
      for (k = 0; k <= 200; k++) {
        x = k <= 90 ? 0.3 + k * (49.5 - 0.3) / 90 : k <= 130 ? 49.5 + (k - 90) / 40 : 50.5 + (k - 130) * 49.5 / 70;
        pts.push(px(x).toFixed(1) + "," + py(volts(x, v.apart)).toFixed(1));
      }
      out.push('<polyline points="' + pts.join(" ") + '" fill="none" stroke-width="2.4" style="' + ink("stroke", GREY) + '"/>');
      out.push(line(px(50), py(volts(49.9, v.apart)), px(50), py(volts(50.1, v.apart)), LEAP, 6));
      out.push(word(px(50) + 12, py(m.middle) + 5, (vi ? "bước nhảy " : "jump ") + t.num(m.leap, 2) + " V", LEAP, "start"));
      out.push(word(X0 + 8, 16, (vi ? "thế so với cặp dưới, V" : "potential above the lower pair, V"), GREY, "start"));
      out.push(word(X1, Y0 + 34, (vi ? "thể tích, mL" : "volume, mL"), GREY, "end"));
      return out.join("");
    },
  };
})());
