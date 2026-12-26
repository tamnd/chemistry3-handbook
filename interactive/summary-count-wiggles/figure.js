/* F7, chapter 8: four molecules and the four steps from the shape to the rows of the vibrations; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("summary-count-wiggles", (function () {
  var S = chbSpace, W = 480, H = 320;
  var DATA = [{"name": "H₂O, C<tspan dy='4' style='font-size:75%'>2v</tspan><tspan dy='-4'>​</tspan>", "sym": "OHH", "at": [[0.0, 0.0, 0.0], [0.0, -0.7574, -0.5866], [0.0, 0.7574, -0.5866]], "scale": 56.4, "heads": ["E", "C<tspan dy='4' style='font-size:75%'>2</tspan><tspan dy='-4'>​</tspan>", "σ(xz)", "σ(yz)"], "lines": [[3, 1, 1, 3], [9, -1, 1, 3], [3, 1, 1, 3]], "rows": ["3A<tspan dy='4' style='font-size:75%'>1</tspan><tspan dy='-4'>​</tspan> + A<tspan dy='4' style='font-size:75%'>2</tspan><tspan dy='-4'>​</tspan> + 2B<tspan dy='4' style='font-size:75%'>1</tspan><tspan dy='-4'>​</tspan> + 3B<tspan dy='4' style='font-size:75%'>2</tspan><tspan dy='-4'>​</tspan>", "2A<tspan dy='4' style='font-size:75%'>1</tspan><tspan dy='-4'>​</tspan> + B<tspan dy='4' style='font-size:75%'>2</tspan><tspan dy='-4'>​</tspan>"]},
    {"name": "NH₃, C<tspan dy='4' style='font-size:75%'>3v</tspan><tspan dy='-4'>​</tspan>", "sym": "NHHH", "at": [[0.0, 0.0, 0.0], [0.9373, 0.0, -0.3815], [-0.4687, 0.8118, -0.3815], [-0.4687, -0.8118, -0.3815]], "scale": 53.4, "heads": ["E", "2C<tspan dy='4' style='font-size:75%'>3</tspan><tspan dy='-4'>​</tspan>", "3σ<tspan dy='4' style='font-size:75%'>v</tspan><tspan dy='-4'>​</tspan>"], "lines": [[4, 1, 2], [12, 0, 2], [6, 0, 2]], "rows": ["3A<tspan dy='4' style='font-size:75%'>1</tspan><tspan dy='-4'>​</tspan> + A<tspan dy='4' style='font-size:75%'>2</tspan><tspan dy='-4'>​</tspan> + 4E", "2A<tspan dy='4' style='font-size:75%'>1</tspan><tspan dy='-4'>​</tspan> + 2E"]},
    {"name": "CH₄, T<tspan dy='4' style='font-size:75%'>d</tspan><tspan dy='-4'>​</tspan>", "sym": "CHHHH", "at": [[0.0, 0.0, 0.0], [0.6276, 0.6276, 0.6276], [0.6276, -0.6276, -0.6276], [-0.6276, 0.6276, -0.6276], [-0.6276, -0.6276, 0.6276]], "scale": 49.7, "heads": ["E", "8C<tspan dy='4' style='font-size:75%'>3</tspan><tspan dy='-4'>​</tspan>", "3C<tspan dy='4' style='font-size:75%'>2</tspan><tspan dy='-4'>​</tspan>", "6S<tspan dy='4' style='font-size:75%'>4</tspan><tspan dy='-4'>​</tspan>", "6σ<tspan dy='4' style='font-size:75%'>d</tspan><tspan dy='-4'>​</tspan>"], "lines": [[5, 2, 1, 1, 3], [15, 0, -1, -1, 3], [9, 0, 1, -1, 3]], "rows": ["A<tspan dy='4' style='font-size:75%'>1</tspan><tspan dy='-4'>​</tspan> + E + T<tspan dy='4' style='font-size:75%'>1</tspan><tspan dy='-4'>​</tspan> + 3T<tspan dy='4' style='font-size:75%'>2</tspan><tspan dy='-4'>​</tspan>", "A<tspan dy='4' style='font-size:75%'>1</tspan><tspan dy='-4'>​</tspan> + E + 2T<tspan dy='4' style='font-size:75%'>2</tspan><tspan dy='-4'>​</tspan>"]},
    {"name": "SF₆, O<tspan dy='4' style='font-size:75%'>h</tspan><tspan dy='-4'>​</tspan>", "sym": "SFFFFFF", "at": [[0.0, 0.0, 0.0], [1.561, 0.0, 0.0], [-1.561, 0.0, 0.0], [0.0, 1.561, 0.0], [0.0, -1.561, 0.0], [0.0, 0.0, 1.561], [0.0, 0.0, -1.561]], "scale": 34.6, "heads": ["E", "8C<tspan dy='4' style='font-size:75%'>3</tspan><tspan dy='-4'>​</tspan>", "6C<tspan dy='4' style='font-size:75%'>2</tspan><tspan dy='-4'>​</tspan>′", "6C<tspan dy='4' style='font-size:75%'>4</tspan><tspan dy='-4'>​</tspan>", "3C<tspan dy='4' style='font-size:75%'>2</tspan><tspan dy='-4'>​</tspan>", "i", "8S<tspan dy='4' style='font-size:75%'>6</tspan><tspan dy='-4'>​</tspan>", "6σ<tspan dy='4' style='font-size:75%'>d</tspan><tspan dy='-4'>​</tspan>", "6S<tspan dy='4' style='font-size:75%'>4</tspan><tspan dy='-4'>​</tspan>", "3σ<tspan dy='4' style='font-size:75%'>h</tspan><tspan dy='-4'>​</tspan>"], "lines": [[7, 1, 1, 3, 3, 1, 1, 3, 1, 5], [21, 0, -1, 3, -3, -3, 0, 3, -1, 5], [15, 0, 1, 1, -1, -3, 0, 3, -1, 5]], "rows": ["A<tspan dy='4' style='font-size:75%'>1g</tspan><tspan dy='-4'>​</tspan> + E<tspan dy='4' style='font-size:75%'>g</tspan><tspan dy='-4'>​</tspan> + T<tspan dy='4' style='font-size:75%'>1g</tspan><tspan dy='-4'>​</tspan> + T<tspan dy='4' style='font-size:75%'>2g</tspan><tspan dy='-4'>​</tspan> + 3T<tspan dy='4' style='font-size:75%'>1u</tspan><tspan dy='-4'>​</tspan> + T<tspan dy='4' style='font-size:75%'>2u</tspan><tspan dy='-4'>​</tspan>", "A<tspan dy='4' style='font-size:75%'>1g</tspan><tspan dy='-4'>​</tspan> + E<tspan dy='4' style='font-size:75%'>g</tspan><tspan dy='-4'>​</tspan> + T<tspan dy='4' style='font-size:75%'>2g</tspan><tspan dy='-4'>​</tspan> + 2T<tspan dy='4' style='font-size:75%'>1u</tspan><tspan dy='-4'>​</tspan> + T<tspan dy='4' style='font-size:75%'>2u</tspan><tspan dy='-4'>​</tspan>"]}];

  function room(p) { return [p[1], p[2], p[0]]; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var d = DATA[v.which - 1], rows = d.rows[1].split(" + ").reduce(function (n, w) { return n + (parseInt(w, 10) || 1); }, 0);
      return { all: d.lines[1][0], vib: d.lines[2][0], places: rows, say: ["stay", "times", "away", "rows"][v.step - 1] };
    },
    draw: function (v, m, t) {
      var d = DATA[v.which - 1], vi = t.lang === "vi", o = { turn: v.turn, tilt: v.tilt, cx: 240, cy: 88, scale: d.scale }, out = [], n = d.heads.length, w = Math.min(52, 340 / n);
      var mol = { atoms: d.at.map(function (p, i) { return [d.sym[i]].concat(room(p)); }), bonds: d.at.slice(1).map(function (p, i) { return [0, i + 1, 1]; }) };
      var words = vi ? ["nguyên tử ở lại", "mọi chuyển động", "dao động"] : ["atoms that stay", "all movements", "vibrations"];
      function put(x, y, s, anchor, look) { out.push('<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="' + anchor + '"' + (look || "") + ">" + s + "</text>"); }
      put(12, 22, d.name, "start", ' style="font-size:15px"');
      d.heads.forEach(function (h, i) { put(122 + (i + 0.5) * w, 196, h, "middle", ' style="font-size:12px"'); });
      out.push('<path d="M10 204H470" stroke="#6B7280" fill="none"/>');
      d.lines.slice(0, v.step).forEach(function (line, k) {
        put(12, 224 + 24 * k, words[k], "start", ' style="font-size:12px"');
        line.forEach(function (x, i) { put(122 + (i + 0.5) * w, 224 + 24 * k, String(x).replace("-", "\u2212"), "middle", ' style="font-size:13px' + (k === 2 ? ";fill:#0F766E" : "") + '"'); });
      });
      if (v.step === 4) put(240, 304, d.rows[1], "middle", ' style="font-size:15px;fill:#0F766E"');
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(S.molecule(mol, o, t.f2)) + out.join("");
    },
  };
})());
