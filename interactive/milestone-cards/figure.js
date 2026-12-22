/* F4, chapter 13: a drawing, four lines, and the InChIKey as the judge. The places of the atoms are the layouts of
   structures/*.yaml, and the keys were made with RDKit 2026.09.3. */
chbFigure("milestone-cards", (function () {
  var W = 430, H = 190, S = 30, CX = 88, CY = 78;
  // p: places of the atoms, a: their letters ("" for a corner), b: bonds (from, to, order; 9 is a wedge), key: the key of the record
  var CARDS = [
    { p: [[-1.73, 0.75], [-0.87, 0.25], [0, 0.75], [0.87, 0.25], [1.73, 0.75], [0.87, -0.75]], a: ["", "", "O", "", "", "O"],
      b: [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1], [3, 5, 2]], key: "XEKOWRVHYACXOJ-UHFFFAOYSA-N",
      lines: [["CCOC(C)=O", "XEKOWRVHYACXOJ-UHFFFAOYSA-N", "same"], ["CCC(=O)OC", "RJUFJBKOKNCXHH-UHFFFAOYSA-N", "isomer"],
        ["CC(=O)OCC", "XEKOWRVHYACXOJ-UHFFFAOYSA-N", "same"], ["CCOCC", "RTZKZFJDLAIYFH-UHFFFAOYSA-N", "formula"]] },
    { p: [[-0.87, 0.75], [0, 0.25], [0, -0.75], [0.87, 0.75]], a: ["", "", "OH", ""], b: [[0, 1, 1], [1, 2, 1], [1, 3, 1]],
      key: "KFZMGEQAYNKOFK-UHFFFAOYSA-N",
      lines: [["CCCO", "BDERNNFJNOPAEC-UHFFFAOYSA-N", "isomer"], ["CC(C)O", "KFZMGEQAYNKOFK-UHFFFAOYSA-N", "same"],
        ["CC(=O)C", "CSCPPACGZOOCGX-UHFFFAOYSA-N", "formula"], ["OC(C)C", "KFZMGEQAYNKOFK-UHFFFAOYSA-N", "same"]] },
    { p: [[-1.68, 1.33], [-1.23, 0.44], [-1.77, -0.4], [-0.23, 0.39], [0.32, 1.23], [1.31, 1.19], [1.77, 0.29], [1.23, -0.55], [0.23, -0.49], [-0.31, -1.33]],
      a: ["O", "", "OH", "", "", "", "", "", "", "OH"],
      b: [[0, 1, 2], [1, 2, 1], [1, 3, 1], [3, 4, 2], [4, 5, 1], [5, 6, 2], [6, 7, 1], [7, 8, 2], [8, 3, 1], [8, 9, 1]], key: "YGSDEFSMJLZEOE-UHFFFAOYSA-N",
      lines: [["O=C(O)c1ccccc1", "WPYMKLBDIGXBTP-UHFFFAOYSA-N", "formula"], ["O=C(O)c1cccc(O)c1", "IJFXRHURBJZNAO-UHFFFAOYSA-N", "isomer"],
        ["O=C(O)c1ccccc1O", "YGSDEFSMJLZEOE-UHFFFAOYSA-N", "same"], ["Oc1ccccc1C(=O)O", "YGSDEFSMJLZEOE-UHFFFAOYSA-N", "same"]] },
    { p: [[-1.73, 1.5], [-1.73, 0.5], [-0.87, 0], [0, 0.5], [0.87, 0], [1.73, 0.5], [1.73, 1.5], [0.87, -1], [0, -1.5], [-0.87, -1], [-1.73, -1.5]],
      a: ["", "O", "", "", "", "", "O", "", "", "", "OH"],
      b: [[0, 1, 1], [1, 2, 1], [2, 3, 2], [3, 4, 1], [4, 5, 1], [5, 6, 2], [4, 7, 2], [7, 8, 1], [8, 9, 2], [9, 2, 1], [9, 10, 1]],
      key: "MWOOGOJBHIARFG-UHFFFAOYSA-N",
      lines: [["O=Cc1ccc(O)c(OC)c1", "MWOOGOJBHIARFG-UHFFFAOYSA-N", "same"], ["O=Cc1ccc(O)cc1", "RGHHSNMVTDWUBI-UHFFFAOYSA-N", "formula"],
        ["COc1ccc(C=O)cc1O", "JVTZFYYHCGSXJV-UHFFFAOYSA-N", "isomer"], ["COc1cc(C=O)ccc1O", "MWOOGOJBHIARFG-UHFFFAOYSA-N", "same"]] },
    { p: [[-1.3, -0.25], [-0.43, 0.25], [-0.43, 1.25], [0.43, -0.25], [0.43, -1.25], [1.3, 0.25]], a: ["", "", "NH2", "", "O", "OH"],
      b: [[0, 1, 1], [1, 2, 9], [1, 3, 1], [3, 4, 2], [3, 5, 1]], key: "QNAYBMKLOCPYGJ-REOHCLBHSA-N",
      lines: [["NCCC(=O)O", "UCMIRNVEIXFBKS-UHFFFAOYSA-N", "isomer"], ["C[C@H](N)C(=O)O", "QNAYBMKLOCPYGJ-REOHCLBHSA-N", "same"],
        ["C[C@@H](N)C(=O)O", "QNAYBMKLOCPYGJ-UWTATZPHSA-N", "hand"], ["N[C@@H](C)C(=O)O", "QNAYBMKLOCPYGJ-REOHCLBHSA-N", "same"]] },
    { p: [[-0.4, 0.75], [0.47, 0.25], [0.47, -0.75], [1.34, 0.75], [-1.5, 0]], a: ["OH", "", "O", "O−", "Na+"], b: [[0, 1, 1], [1, 2, 2], [1, 3, 1]],
      key: "UIIMBOGNXHQVGW-UHFFFAOYSA-M",
      lines: [["[Na+].[Na+].[O-]C(=O)[O-]", "CDBYLPFSWZWCQE-UHFFFAOYSA-L", "formula"], ["OC(=O)[O-].[Na+]", "UIIMBOGNXHQVGW-UHFFFAOYSA-M", "same"],
        ["[K+].OC(=O)[O-]", "TYJJADVDDVDEDZ-UHFFFAOYSA-M", "formula"], ["[Na+].OC(=O)[O-]", "UIIMBOGNXHQVGW-UHFFFAOYSA-M", "same"]] },
  ];

  function pick(v) {
    return CARDS[Math.round(v.card) - 1].lines[Math.round(v.line) - 1];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var line = pick(v);
      // the atoms that the line writes: letters outside the hydrogens that stand in square brackets
      return { atoms: line[0].replace(/Na|K/g, "X").replace(/@+H/g, "").replace(/[^CcNOoX]/g, "").length, say: line[2] };
    },
    draw: function (v, m, t) {
      var card = CARDS[Math.round(v.card) - 1], line = pick(v), good = m.say === "same";
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function text(x, y, s, size, anchor, mono) {
        out.push('<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '" style="font-size:' + size + "px" + (mono ? ";font-family:monospace" : "") +
          '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>");
      }
      function at(i) {
        return [CX + S * card.p[i][0], CY + S * card.p[i][1]];
      }
      function stroke(x1, y1, x2, y2) {
        out.push('<path class="vel" style="stroke-width:1.6" d="M' + t.f2(x1) + " " + t.f2(y1) + " L" + t.f2(x2) + " " + t.f2(y2) + '"/>');
      }
      out.push('<rect class="box" x="4" y="4" width="168" height="182" rx="6"/>');
      card.b.forEach(function (b) {
        var p = at(b[0]), q = at(b[1]), d = Math.hypot(q[0] - p[0], q[1] - p[1]), u = [(q[0] - p[0]) / d, (q[1] - p[1]) / d], n = [-u[1], u[0]];
        if (card.a[b[0]]) p = [p[0] + 9 * u[0], p[1] + 9 * u[1]];
        if (card.a[b[1]]) q = [q[0] - 9 * u[0], q[1] - 9 * u[1]];
        if (b[2] === 9) {
          out.push('<path class="vel" style="stroke-width:0.8" d="M' + t.f2(p[0]) + " " + t.f2(p[1]) + " L" + t.f2(q[0] + 3 * n[0]) + " " +
            t.f2(q[1] + 3 * n[1]) + " L" + t.f2(q[0] - 3 * n[0]) + " " + t.f2(q[1] - 3 * n[1]) + ' Z"/>');
          return;
        }
        (b[2] === 2 ? [-1.8, 1.8] : [0]).forEach(function (k) {
          stroke(p[0] + k * n[0], p[1] + k * n[1], q[0] + k * n[0], q[1] + k * n[1]);
        });
      });
      card.a.forEach(function (s, i) {
        if (!s) return;
        var p = at(i), left = s === "OH" && p[0] < CX - 5;
        if (left) text(p[0] + 5, p[1] + 4.5, "HO", 13, "end");
        else if (s === "NH2") text(p[0] - 5, p[1] + 6, 'NH<tspan dy="3" style="font-size:9px">2</tspan>', 13, "start");
        else if (s === "OH") text(p[0] - 5, p[1] + 4.5, s, 13, "start");
        else if (s.length > 1) text(p[0] - 5, p[1] + 4.5, s.slice(0, -1) + '<tspan dy="-4" style="font-size:9px">' + s.slice(-1) + "</tspan>", 13, "start");
        else text(p[0], p[1] + 4.5, s, 13);
      });
      text(88, 178, card.key, 8.2);
      if (good) out.push('<rect class="soft" x="184" y="78" width="242" height="60" rx="5"/>');
      text(186, 24, String.fromCharCode(96 + Math.round(v.line)) + ")", 13, "start");
      text(204, 24, line[0], 14, "start", true);
      out.push('<path class="' + (good ? "path" : "box") + '" d="M300 36 L300 66 M294 58 L300 67 L306 58"/>');
      text(305, 100, line[1], 12.5);
      text(305, 125, good ? "=" : "≠", 18);
      text(305, 156, card.key, 12.5);
      return out.join("");
    },
  };
})());
