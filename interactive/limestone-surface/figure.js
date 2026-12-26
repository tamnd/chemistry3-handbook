/* E2, chapter 7: one unit of calcium carbonate leaves the edge of a step on calcite, or comes back; see figure.yaml.
   Lengths are in angstroms. n is the height over the surface, u and w lie in it. */
chbFigure("limestone-surface", (function () {
  var S = chbSpace, W = 440, H = 300, A = 4.9869, C = 17.0335, X = 0.26569, WIDE = 8.2;
  var CENTRES = [[0, 0, 0], [2 / 3, 1 / 3, 1 / 3], [1 / 3, 2 / 3, 2 / 3]];
  var CA = "#A7E0FE", CARBON = "#43474D", OXYGEN = "#C30503", HYDROGEN = "#FFFFFF";
  function dot(a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; }
  function cross(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
  function unit(a) { var d = Math.sqrt(dot(a, a)); return [a[0] / d, a[1] / d, a[2] / d]; }
  function cart(p) { return [A * (p[0] - p[1] / 2), A * p[1] * Math.sqrt(3) / 2, C * p[2]]; }
  var N = [1 / A, 1 / (A * Math.sqrt(3)), 4 / C], D = 1 / Math.sqrt(dot(N, N));          // the planes (1 0 -1 4), 3.03 angstroms apart
  var EN = unit(N), EU = [-0.5, Math.sqrt(3) / 2, 0], EW = cross(EU, EN);
  function own(p) { var q = cart(p); return [dot(q, EU), dot(q, EN), dot(q, EW)]; }

  /* the ions of the stone: calcium, and carbonate with its three oxygen atoms */
  var IONS = [];
  (function () {
    var i, j, k;
    CENTRES.forEach(function (c) {
      [0, 0.25, 0.5, 0.75].forEach(function (z, q) {
        for (i = -7; i <= 7; i++) for (j = -7; j <= 7; j++) for (k = -2; k <= 2; k++) {
          var p = [c[0] + i, c[1] + j, c[2] + z + k], at = own(p), layer = Math.round(at[1] / D), sign = q === 1 ? 1 : -1;
          if (layer > 0 || layer < -1 || Math.abs(at[0]) > WIDE || Math.abs(at[2]) > WIDE || (layer === 0 && at[2] > 1)) continue;
          IONS.push({ at: at, layer: layer, o: q % 2 ? [[X, 0], [0, X], [-X, -X]].map(function (d) { return own([p[0] + sign * d[0], p[1] + sign * d[1], p[2]]); }) : null });
        }
      });
    });
  })();
  /* the unit that goes: the calcium and the carbonate of the top layer that are nearest to the middle of the edge */
  function edge(want) {
    var best = -1, far = 1e9;
    IONS.forEach(function (ion, i) {
      if (ion.layer || !ion.o === want) return;
      var d = Math.hypot(ion.at[0] - (want ? -1 : 1), 2 * (ion.at[2] - 1));
      if (d < far) { far = d; best = i; }
    });
    return best;
  }
  var GOCO = edge(true), GOCA = edge(false), SITE = IONS[GOCO];
  /* the oxygen of that carbonate that looks out of the stone takes the proton */
  var OUT = [0, 1, 2].sort(function (a, b) { return SITE.o[b][1] + SITE.o[b][2] - SITE.o[a][1] - SITE.o[a][2]; })[0];
  function add(a, b, k) { return [a[0] + k * b[0], a[1] + k * b[1], a[2] + k * b[2]]; }
  function sub(a, b) { return add(a, b, -1); }

  /* a hydrogencarbonate ion of its own: middle, and two directions in its plane */
  function bicarbonate(at, p, q) {
    var o = [90, 210, 330].map(function (g) { var a = g * Math.PI / 180; return add(add(at, p, 1.27 * Math.cos(a)), q, 1.27 * Math.sin(a)); });
    return [["C", at], ["O", o[0], 0], ["O", o[1], 0], ["O", o[2], 0], ["H", add(add(o[0], p, 0.93), q, 0.25), 1]];
  }
  var GAS = [-2.4, 8.2, 3.2], WATER = [2.8, 7.4, 3.4];

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var ca = v.s === 3 ? 1 : 0, b = v.s === 3 ? 2 : v.s === 2 ? 1 : 0;
      return { ca: ca, hco3: b, sum: 2 * ca - b, say: ["rest", "come", "proton", "gone"][v.s] };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 152, cy: H / 2, scale: 11 }, all = [], vi = t.lang === "vi", out;
      function ball(p, r, fill, ring) {
        var q = S.place([p[0], p[1] - 2, p[2]], o, true);
        all.push({ z: q.z, svg: '<circle cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(o.scale * r) + '" fill="' + fill + '" stroke="' + (ring ? "#BE123C" : "#1a1a1a") + '" stroke-width="' + (ring ? 2.2 : 0.7) + '"/>' });
        return q;
      }
      function bond(a, b) {
        all.push({ z: (a.z + b.z) / 2 - 0.01, svg: '<line stroke="#1a1a1a" stroke-width="2.4" x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '"/>' });
      }
      /* parts are [element, place, number of the part to which it is bound] */
      function group(parts, ring) {
        var on = [];
        parts.forEach(function (p) {
          var q = ball(p[1], { C: 0.42, O: 0.62, H: 0.4 }[p[0]], { C: CARBON, O: OXYGEN, H: HYDROGEN }[p[0]], ring);
          if (p.length > 2) bond(on[p[2]], q);
          on.push(q);
        });
      }
      IONS.forEach(function (ion, i) {
        var mine = i === GOCO || i === GOCA;
        if (mine && v.s === 3) return;
        if (!ion.o) { ball(ion.at, 0.95, CA, mine); return; }
        var parts = [["C", ion.at]].concat(ion.o.map(function (p) { return ["O", p, 0]; }));
        if (mine && v.s === 2) parts.push(["H", add(ion.o[OUT], unit(sub(ion.o[OUT], ion.at)), 0.97), OUT + 1]);
        group(parts, mine);
      });
      if (v.s === 1) {
        group([["C", GAS], ["O", add(GAS, [1, 0.25, 0], 1.13), 0], ["O", add(GAS, [1, 0.25, 0], -1.13), 0]]);
        group([["O", WATER], ["H", add(WATER, [0.76, 0.59, 0], 1), 0], ["H", add(WATER, [-0.76, 0.59, 0], 1), 0]]);
      }
      if (v.s >= 2) group(bicarbonate(v.s === 2 ? GAS : [-5, 8.6, 1.5], [1, 0, 0], [0, 1, 0]));
      if (v.s === 3) {
        ball([-0.4, 8, 3.8], 0.95, CA, true);
        group(bicarbonate([4.4, 8.6, 0.6], [0.8, 0, 0.6], [0, 1, 0]), true);
      }
      out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      [[CA, "calcium", "calcium"], [CARBON, "carbon", "carbon"], [OXYGEN, "oxygen", "oxygen"], [HYDROGEN, "hydrogen", "hydrogen"]].forEach(function (r, i) {
        out += '<circle cx="334" cy="' + (26 + 24 * i) + '" r="7" fill="' + r[0] + '" stroke="#1a1a1a" stroke-width="0.8"/><text class="lab" x="348" y="' + (30 + 24 * i) + '">' + r[vi ? 2 : 1] + "</text>";
      });
      return out + '<circle cx="334" cy="126" r="7" fill="none" stroke="#BE123C" stroke-width="2.2"/><text class="lab" x="348" y="130">' + (vi ? "phần rời đi" : "what goes") + "</text>";
    },
  };
})());
