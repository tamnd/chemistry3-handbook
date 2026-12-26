/* F7, chapter 14: the ten carbon atoms of bullvalene in one of the three steps; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("bullvalene-one-step", (function () {
  var S = chbSpace, W = 440, H = 290, START = [[0.0, 0.0, 1.59201], [1.4267, 0.0, 1.06781], [-0.71335, 1.2355584435793, 1.06781], [-0.71335, -1.2355584435793, 1.06781], [1.792, 0.0, -0.22149], [-0.896, 1.5519175235817, -0.22149], [-0.896, -1.5519175235817, -0.22149], [0.8833, 0.0, -1.37699], [-0.44165, 0.7649602391628, -1.37699], [-0.44165, -0.7649602391628, -1.37699]];
  var DOUBLE = [[1, 4], [2, 5], [3, 6]], STEP = [
    { now: [[0.2070881013744, 0.0, 1.6227861437568], [1.5236594209785, 0.0, 0.9689085555219], [-0.9897199458263, 0.7649602391628, 1.0543294605737], [-0.9897199458263, -0.7649602391628, 1.0543294605737], [1.7468506523349, 0.0, -0.3524257149205], [-0.9043718487868, 1.5519175235817, -0.1843512387317], [-0.9043718487868, -1.5519175235817, -0.1843512387318], [0.683036132831, 0.0, -1.4380394575071], [-0.1862253591462, 1.2355584435793, -1.2705929852674], [-0.1862253591462, -1.2355584435793, -1.2705929852675]],
      bonds: [[0, 1], [0, 2], [0, 3], [1, 4], [2, 5], [3, 6], [4, 7], [5, 8], [6, 9], [7, 8], [7, 9]], gone: [8, 9], come: [2, 3], twos: [[6, 9], [5, 8], [1, 4]], ring: [0, 2, 3] },
    { now: [[-0.1035440506872, 0.1793435566117, 1.6227861437568], [1.1573349729132, -0.4746424961364, 1.0543294605737], [-0.7618297104892, 1.3195277652829, 0.9689085555219], [-0.1676150270868, -1.2396027352991, 1.0543294605737], [1.7961859243934, -0.007250233726, -0.1843512387317], [-0.8734253261674, 1.5128170415394, -0.3524257149205], [-0.8918140756066, -1.5591677573077, -0.1843512387317], [1.1631376795731, 0.4565033299401, -1.2705929852675], [-0.3415180664155, 0.5915266427343, -1.4380394575071], [-0.9769123204269, -0.7790551136392, -1.2705929852675]],
      bonds: [[0, 1], [0, 2], [0, 3], [1, 4], [2, 5], [3, 6], [4, 7], [5, 8], [6, 9], [7, 8], [8, 9]], gone: [7, 9], come: [1, 3], twos: [[4, 7], [6, 9], [2, 5]], ring: [0, 1, 3] },
    { now: [[-0.1035440506872, -0.1793435566117, 1.6227861437568], [1.1573349729132, 0.4746424961364, 1.0543294605737], [-0.1676150270868, 1.2396027352991, 1.0543294605737], [-0.7618297104892, -1.3195277652829, 0.9689085555219], [1.7961859243934, 0.007250233726, -0.1843512387317], [-0.8918140756066, 1.5591677573077, -0.1843512387317], [-0.8734253261674, -1.5128170415394, -0.3524257149205], [1.1631376795731, -0.4565033299401, -1.2705929852675], [-0.9769123204269, 0.7790551136392, -1.2705929852675], [-0.3415180664155, -0.5915266427343, -1.4380394575071]],
      bonds: [[0, 1], [0, 2], [0, 3], [1, 4], [2, 5], [3, 6], [4, 7], [5, 8], [6, 9], [8, 9], [7, 9]], gone: [7, 8], come: [1, 2], twos: [[5, 8], [4, 7], [3, 6]], ring: [0, 1, 2] },
  ];

  function room(p) { return [p[1], p[2], p[0]]; }               // in this volume x is to the reader, y to the right, z up
  function balls(list, sticks, o, t) {                          // list: {p, r, fill, word, ink, ring}; sticks: [i, j, how many lines, look]
    var out = [], at = list.map(function (b) { return S.place(room(b.p), o); });
    sticks.forEach(function (s) {
      var a = list[s[0]], b = list[s[1]], d = Math.hypot(a.p[0] - b.p[0], a.p[1] - b.p[1], a.p[2] - b.p[2]), k, e;
      e = [Math.min(0.49, a.r / d), 1 - Math.min(0.49, b.r / d)].map(function (w) { return S.place(room(a.p.map(function (x, i) { return x + w * (b.p[i] - x); })), o); });
      var dx = e[1].x - e[0].x, dy = e[1].y - e[0].y, n = Math.hypot(dx, dy) || 1;
      for (k = 0; k < s[2]; k++) {
        var g = (2 * k - s[2] + 1) * 3.2 / n;
        out.push({ z: (at[s[0]].z + at[s[1]].z) / 2 - 0.01, svg: "<line " + (s[3] || 'class="stick"') + ' x1="' + t.f2(e[0].x - g * dy) + '" y1="' + t.f2(e[0].y + g * dx) + '" x2="' + t.f2(e[1].x - g * dy) + '" y2="' + t.f2(e[1].y + g * dx) + '"/>' });
      }
    });
    list.forEach(function (b, i) {
      var r = o.scale * at[i].f * b.r, q = 'cx="' + t.f2(at[i].x) + '" cy="' + t.f2(at[i].y) + '"', svg = '<circle class="atom" ' + q + ' r="' + t.f2(r) + '" fill="' + b.fill + '"/>';
      if (b.ring) svg += "<circle " + q + ' r="' + t.f2(r + 5) + '" fill="none" stroke="#15803D" stroke-width="3"/>';
      if (b.word) svg += '<text class="symbol" x="' + t.f2(at[i].x) + '" y="' + t.f2(at[i].y + 0.4 * r) + '" font-size="' + t.f2(1.15 * r) + '" fill="' + (b.ink || "#1F2328") + '" text-anchor="middle">' + b.word + "</text>";
      out.push({ z: at[i].z, svg: svg });
    });
    return out;
  }
  function shape(v) { var now = STEP[v.bond - 1].now; return START.map(function (p, i) { return p.map(function (x, k) { return x + v.step / 100 * (now[i][k] - x); }); }); }
  function far(p, pair) { var a = p[pair[0]], b = p[pair[1]]; return Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]); }
  function has(list, b) { return list.some(function (q) { return (q[0] === b[0] && q[1] === b[1]) || (q[0] === b[1] && q[1] === b[0]); }); }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var p = shape(v), q = STEP[v.bond - 1];
      return { open: far(p, q.gone), close: far(p, q.come), say: v.step === 0 ? "rest" : v.step === 100 ? "end" : "way" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 220, cy: 145, scale: 60 }, q = STEP[v.bond - 1], late = v.step >= 50, twos = late ? q.twos : DOUBLE, ring = late ? q.ring : [7, 8, 9], sticks = [];
      var list = shape(v).map(function (p, i) {
        var two = twos.some(function (b) { return b[0] === i || b[1] === i; });
        return { p: p, r: 0.27, fill: ring.indexOf(i) >= 0 ? "#F6C98A" : two ? "#A9C0F2" : "#D8DDE4", word: i + 1 };
      });
      q.bonds.forEach(function (b) { sticks.push([b[0], b[1], has(twos, b) ? 2 : 1]); });
      sticks.push([q.gone[0], q.gone[1], 1, 'stroke="#BE123C" stroke-width="4"' + (late ? ' stroke-dasharray="5 5"' : "")]);
      sticks.push([q.come[0], q.come[1], 1, 'stroke="#15803D" stroke-width="4"' + (late ? "" : ' stroke-dasharray="5 5"')]);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(balls(list, sticks, o, t));
    },
  };
})());
