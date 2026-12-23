/* A2, chapter 4: what stays and what leaves after a McLafferty rearrangement. See figure.yaml. */
chbFigure("mclafferty-builder", (function () {
  var W = 480, H = 310, ION = "#B45309", LOST = "#BE123C", SUB = "₀₁₂₃₄₅₆₇₈₉", Y = 92, BASE = 262, X0 = 30, K = 4.6;
  var BESIDE = [["H", 1], ["CH₃", 15], ["CH₃O", 31], ["C₂H₅", 29]], TWO = ["CH₂", "CH(CH₃)", "C(CH₃)₂"];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, hex) { return '<text class="lab" text-anchor="middle" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '"' + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + s + "</text>"; }
  function line(x1, y1, x2, y2, style) { return '<line x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" style="' + (style || "stroke:var(--ink, #1a1a1a);stroke-width:1.6") + '"/>'; }
  function x(m) { return X0 + K * (m - 20); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var ion = 43 + BESIDE[v.beside - 1][1] + 14 * v.two, alkene = 28 + 14 * v.far;
      return { whole: ion + alkene, ion: ion, alkene: alkene, say: v.two ? "near" : v.far ? "far" : "short" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], n;
      var tail = v.far ? "C" + (v.far > 1 ? SUB[v.far] : "") + "H" + SUB[2 * v.far + 1] : "";
      var parts = [[46, BESIDE[v.beside - 1][0]], [104, "C"], [180, TWO[v.two]], [292, "CH₂"], [358, v.far ? "CH₂" : "CH₃"]].concat(v.far ? [[428, tail]] : []);
      for (n = 0; n < parts.length - 1; n++) out.push(line(parts[n][0] + (n === 1 ? 8 : n === 2 ? 34 : 20), Y - 5, parts[n + 1][0] - (n === 0 ? 8 : n === 1 ? 34 : 18), Y - 5));
      out.push(line(101, Y - 19, 101, Y - 38), line(107, Y - 19, 107, Y - 38), word(104, Y - 43, "O"));
      parts.forEach(function (p, i) { out.push(word(p[0], Y, p[1])); if (i > 0 && i < 5) out.push(word(p[0], Y + 21, String(i), "#6B7280")); });
      out.push(line(243, 34, 243, Y + 30, ink("stroke", LOST) + ";stroke-width:2.2;stroke-dasharray:5 3"));
      out.push(word(122, 24, vi ? "ở lại, cùng một H" : "stays, with one H more", ION), word(356, 24, vi ? "rời đi" : "leaves", LOST));
      out.push(line(x(20), BASE, x(114), BASE, "stroke:var(--ink, #1a1a1a);stroke-width:1.2"));
      for (n = 20; n < 111; n += 10) out.push(line(x(n), BASE, x(n), BASE + 5, "stroke:var(--ink, #1a1a1a);stroke-width:1.2"), word(x(n), BASE + 20, String(n)));
      out.push(line(x(m.alkene), BASE, x(m.alkene), BASE - 48, ink("stroke", LOST) + ";stroke-width:1.8;stroke-dasharray:4 3"));
      out.push(line(x(m.ion), BASE, x(m.ion), BASE - 84, ink("stroke", ION) + ";stroke-width:5"));
      out.push(word(x(m.ion), BASE - 91, String(m.ion), ION), word(x(m.alkene) + (Math.abs(m.alkene - m.ion) < 6 ? 16 : 0), BASE - 54, String(m.alkene), LOST));
      out.push('<text class="lab" text-anchor="middle" x="' + x(67).toFixed(1) + '" y="' + (BASE + 39) + '" font-style="italic">m/z</text>');
      return out.join("");
    }
  };
})());
