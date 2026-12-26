/* I2, chapter 2: a metal with six places. The reader picks the metal and the ligands from a closed list, and the figure writes the name by the
   rules of the chapter. It says nothing about whether an ion has been made. See figure.yaml. */
chbFigure("build-a-name", (function () {
  var W = 460, H = 372, CX = 230, CY = 152, R = 92;
  // six places on the page: 1 above, 2 behind right, 3 below, 4 in front right, 5 in front left, 6 behind left. Two and two are neighbours: 1 2, 3 4, 5 6
  var AT = [[0, 1], [0.86, 0.42], [0, -1], [0.86, -0.42], [-0.86, -0.42], [-0.86, 0.42]], BACK = [0, 1, 0, 0, 0, 1], FRONT = [0, 0, 0, 1, 1, 0];
  // the same places in space: 1 is across from 3, 2 from 5, 4 from 6
  var CORNER = [[0, 0, 1], [0, 1, 0], [0, 0, -1], [1, 0, 0], [0, -1, 0], [-1, 0, 0]];
  // the metal: symbol, oxidation number, name, name in a negative ion
  var METALS = [["Co", 3, "cobalt", "cobaltate"], ["Cr", 3, "chromium", "chromate"], ["Ni", 2, "nickel", "nickelate"], ["Fe", 2, "iron", "ferrate"],
    ["Pt", 4, "platinum", "platinate"]];
  var ROMAN = { 2: "II", 3: "III", 4: "IV" };
  // the ligand: letters at the place, charge, name, colour, hands, whether the name needs brackets
  var LIGANDS = [["H₂O", 0, "aqua", "#C2410C", 1], ["NH₃", 0, "ammine", "#2563EB", 1], ["Cl", -1, "chlorido", "#15803D", 1],
    ["Br", -1, "bromido", "#9A3412", 1], ["OH", -1, "hydroxido", "#0E7490", 1], ["NCS", -1, "thiocyanato-κN", "#A16207", 1, true],
    ["N", 0, "ethane-1,2-diamine", "#1D4ED8", 2, true], ["O", -2, "oxalato", "#B91C1C", 2]];
  var GREEK = ["", "", "di", "tri", "tetra", "penta", "hexa"], TIMES = ["", "", "bis", "tris", "tetrakis", "pentakis", "hexakis"];

  // What stands at the six places. A ligand with two hands takes its place and the partner; the first one of a pair decides.
  function filled(v) {
    var p = [v.p1, v.p2, v.p3, v.p4, v.p5, v.p6].map(function (k) { return k - 1; });
    [0, 2, 4].forEach(function (i) {
      var two = LIGANDS[p[i]][4] === 2 ? p[i] : LIGANDS[p[i + 1]][4] === 2 ? p[i + 1] : -1;
      if (two >= 0) { p[i] = p[i + 1] = two; }
    });
    return p;
  }

  function count(p) {
    var n = LIGANDS.map(function () { return 0; });
    p.forEach(function (k) { n[k] += 1 / LIGANDS[k][4]; });
    return n;
  }

  function pieces(v, n, charge) {
    var m = METALS[v.metal - 1], used = LIGANDS.map(function (l, k) { return [l[2], n[k], l[5], l[4]]; }).filter(function (l) { return l[1] > 0; });
    used.sort(function (a, b) { return a[0] < b[0] ? -1 : 1; });                      // by the alphabet, without the word that counts
    return used.map(function (l) {
      var many = l[2] || l[3] === 2;
      return l[1] === 1 ? (l[2] ? "(" + l[0] + ")" : l[0]) : many ? TIMES[l[1]] + "(" + l[0] + ")" : GREEK[l[1]] + l[0];
    }).concat([(charge < 0 ? m[3] : m[2]) + "(" + ROMAN[m[1]] + ")"]);
  }

  // All turns and mirrors of the octahedron as lists of places: the ways to send the corners to corners so that across stays across.
  var MOVES = (function () {
    var out = [];
    function same(a, b) { return a[0] === b[0] && a[1] === b[1] && a[2] === b[2]; }
    [[0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]].forEach(function (q) {
      for (var s = 0; s < 8; s++) {
        out.push(CORNER.map(function (c) {
          var d = [0, 1, 2].map(function (k) { return c[q[k]] * (s >> k & 1 ? -1 : 1) || 0; });
          return CORNER.findIndex(function (e) { return same(d, e); });
        }));
      }
    });
    return out;
  })();

  // How many drawings the name allows. Mirror images count as one. A state gives each place a ligand and, for two hands, its partner.
  function forms(n) {
    var seen = {}, found = 0;
    function word(s, move) {
      var w = [];
      s.forEach(function (x, i) { w[move[i]] = x[0] + (x[1] < 0 ? "" : ":" + move[x[1]]); });
      return w.join(" ");
    }
    function fill(s, left) {
      var i = s.findIndex(function (x) { return !x; });
      if (i < 0) {
        if (!seen[word(s, MOVES[0])]) {
          found += 1;
          MOVES.forEach(function (m) { seen[word(s, m)] = true; });
        }
        return;
      }
      left.forEach(function (many, k) {
        if (!many) { return; }
        var rest = left.slice();
        rest[k] -= 1;
        if (LIGANDS[k][4] === 1) {
          fill(s.map(function (x, j) { return j === i ? [k, -1] : x; }), rest);
        } else {
          CORNER.forEach(function (c, j) {
            var across = c[0] === -CORNER[i][0] && c[1] === -CORNER[i][1] && c[2] === -CORNER[i][2];
            if (j > i && !s[j] && !across) { fill(s.map(function (x, h) { return h === i ? [k, j] : h === j ? [k, i] : x; }), rest); }
          });
        }
      });
    }
    fill([null, null, null, null, null, null], n);
    return found;
  }

  function lines(parts, wide) {
    var out = [""];
    parts.forEach(function (p) {
      if (out[out.length - 1] && out[out.length - 1].length + p.length > wide) { out.push(""); }
      out[out.length - 1] += p;
    });
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = count(filled(v)), charge = METALS[v.metal - 1][1];
      n.forEach(function (m, k) { charge += m * LIGANDS[k][1]; });
      return { ligands: n.reduce(function (a, b) { return a + b; }, 0), neighbours: 6, charge: charge, say: forms(n) > 1 ? "open" : "one" };
    },
    draw: function (v, m, t) {
      var p = filled(v), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      var at = AT.map(function (a) { return [CX + R * a[0], CY - R * a[1]]; });
      function ink(w) { return ' style="stroke:var(--ink, #1a1a1a);stroke-width:' + w + '"'; }
      function ball(i) {
        var l = LIGANDS[p[i]], a = at[i], u = [AT[i][0], AT[i][1]];
        out.push('<circle cx="' + t.f2(a[0]) + '" cy="' + t.f2(a[1]) + '" r="22" fill="' + l[3] + '" stroke="#ffffff" stroke-width="1.5"/>' +
          '<text x="' + t.f2(a[0]) + '" y="' + t.f2(a[1] + 5) + '" text-anchor="middle" font-size="14" font-weight="bold" fill="#ffffff">' + l[0] + "</text>");
        out.push('<text class="lab" x="' + t.f2(a[0] + (u[0] ? 34 * Math.sign(u[0]) : -30)) + '" y="' + t.f2(a[1] + (u[0] ? 5 : 5 - 12 * u[1])) +
          '" text-anchor="' + (u[0] > 0 ? "start" : "end") + '">' + (i + 1) + "</text>");
      }
      function bond(i) {
        var a = at[i], k, x, y, d = Math.hypot(a[0] - CX, a[1] - CY), n = [-(a[1] - CY) / d, (a[0] - CX) / d];
        if (FRONT[i]) {
          out.push('<path d="M' + CX + " " + CY + "L" + t.f2(a[0] + 6 * n[0]) + " " + t.f2(a[1] + 6 * n[1]) + "L" + t.f2(a[0] - 6 * n[0]) + " " + t.f2(a[1] - 6 * n[1]) +
            'Z" style="fill:var(--ink, #1a1a1a)"/>');
        } else if (BACK[i]) {
          for (k = 5; k < 15; k++) {
            x = CX + (a[0] - CX) * k / 19; y = CY + (a[1] - CY) * k / 19;
            out.push('<line x1="' + t.f2(x + 0.4 * k * n[0]) + '" y1="' + t.f2(y + 0.4 * k * n[1]) + '" x2="' + t.f2(x - 0.4 * k * n[0]) + '" y2="' +
              t.f2(y - 0.4 * k * n[1]) + '"' + ink(1.6) + "/>");
          }
        } else {
          out.push('<line x1="' + CX + '" y1="' + CY + '" x2="' + t.f2(a[0]) + '" y2="' + t.f2(a[1]) + '"' + ink(2.4) + "/>");
        }
      }
      [0, 2, 4].forEach(function (i) {                       // the bow of a ligand with two hands
        if (LIGANDS[p[i]][4] < 2) { return; }
        var a = at[i], b = at[i + 1], x = (a[0] + b[0]) / 2 - CX, y = (a[1] + b[1]) / 2 - CY, s = 2.15;
        out.push('<path d="M' + t.f2(a[0]) + " " + t.f2(a[1]) + "Q" + t.f2(CX + s * x) + " " + t.f2(CY + s * y) + " " + t.f2(b[0]) + " " + t.f2(b[1]) +
          '" fill="none" stroke="' + LIGANDS[p[i]][3] + '" stroke-width="5"/>');
      });
      [1, 5, 0, 2].forEach(function (i) { bond(i); ball(i); });
      [3, 4].forEach(bond);
      out.push('<circle cx="' + CX + '" cy="' + CY + '" r="21" fill="#CBD5E1" stroke="#475569" stroke-width="1.5"/>' +
        '<text x="' + CX + '" y="' + (CY + 5) + '" text-anchor="middle" font-size="15" font-weight="bold" fill="#1F2328">' + METALS[v.metal - 1][0] + "</text>");
      [3, 4].forEach(ball);
      out.push('<line x1="16" y1="290" x2="' + (W - 16) + '" y2="290" stroke="#CBD5E1" stroke-width="1"/>');
      lines(pieces(v, count(p), m.charge), 50).forEach(function (s, i) {
        out.push('<text class="lab" x="16" y="' + (314 + 21 * i) + '" style="font-weight:bold">' + s + "</text>");
      });
      out.push('<text class="lab" x="' + (W - 12) + '" y="24" text-anchor="end">' + (vi ? "điện tích " : "charge ") +
        (m.charge > 0 ? m.charge + "+" : m.charge < 0 ? -m.charge + "−" : "0") + "</text>");
      return out.join("");
    },
  };
})());
