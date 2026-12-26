/* B1, chapter 10: the two rings of glucose from structures/alpha-d-glucose.yaml and beta-d-glucose.yaml, in angstroms. The ring lies level, y goes up,
   and carbon 1 (atom 5) is on the right. Atom 7 is the oxygen atom at carbon 1. The still picture is figs/B1/b1-10-glucose-ring-in-space.py. */
chbFigure("glucose-ring-in-space", (function () {
  var S = chbSpace, W = 440, H = 300, GREEN = "#4D7C0F", ALPHA = "#B45309", BETA = "#1D4ED8";
  var FORMS = [
    [["C", -1.272, 0.246, -2.564], ["C", -0.631, -0.239, -1.256], ["C", -1.441, 0.232, -0.035], ["C", -0.75, -0.232, 1.249], ["C", 0.706, 0.225, 1.259],
     ["C", 1.398, -0.235, -0.035], ["O", 0.718, 0.249, -1.183], ["O", 2.714, 0.302, -0.037], ["O", 1.359, -0.308, 2.421], ["O", -1.455, 0.302, 2.379],
     ["O", -2.779, -0.276, -0.071], ["O", -2.531, -0.376, -2.802], ["H", -1.411, 1.333, -2.552], ["H", -0.617, 0.02, -3.411], ["H", -0.617, -1.338, -1.283],
     ["H", -1.514, 1.327, -0.029], ["H", -0.815, -1.323, 1.347], ["H", 0.752, 1.317, 1.353], ["H", 1.487, -1.327, -0.07], ["H", 3.096, 0.008, -0.882],
     ["H", 2.302, -0.068, 2.313], ["H", -0.871, 0.134, 3.147], ["H", -3.139, -0.098, 0.825], ["H", -3.02, -0.366, -1.95]],
    [["C", -1.277, 0.26, -2.56], ["C", -0.641, -0.239, -1.254], ["C", -1.439, 0.245, -0.033], ["C", -0.756, -0.238, 1.246], ["C", 0.705, 0.212, 1.268],
     ["C", 1.414, -0.208, -0.033], ["O", 0.716, 0.228, -1.193], ["O", 1.559, -1.623, -0.048], ["O", 1.344, -0.36, 2.419], ["O", -1.461, 0.299, 2.378],
     ["O", -2.79, -0.232, -0.068], ["O", -2.556, -0.321, -2.794], ["H", -0.634, 0.014, -3.412], ["H", -1.383, 1.351, -2.551], ["H", -0.653, -1.337, -1.287],
     ["H", -1.488, 1.341, -0.023], ["H", -0.836, -1.328, 1.339], ["H", 0.744, 1.302, 1.381], ["H", 2.421, 0.223, -0.047], ["H", 2.185, -1.803, -0.774],
     ["H", 1.572, -1.279, 2.164], ["H", -0.87, 0.155, 3.145], ["H", -3.136, -0.068, 0.835], ["H", -3.029, -0.325, -1.933]]];
  var BONDS = [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [1, 6], [5, 6], [5, 7], [4, 8], [3, 9], [2, 10], [0, 11], [0, 12], [0, 13], [1, 14], [2, 15], [3, 16], [4, 17],
    [5, 18], [7, 19], [8, 20], [9, 21], [10, 22], [11, 23]];
  function rise(a) { return Math.asin((a[7][2] - a[5][2]) / Math.hypot(a[7][1] - a[5][1], a[7][2] - a[5][2], a[7][3] - a[5][3])) * 180 / Math.PI; }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var alpha = Math.round(v.form) === 2;
      return { rise: rise(FORMS[alpha ? 1 : 0]), say: Math.abs(v.tilt) >= 60 ? "above" : alpha ? "alpha" : "beta" };
    },
    draw: function (v, m, t) {
      var alpha = Math.round(v.form) === 2, atoms = FORMS[alpha ? 1 : 0], ink = alpha ? ALPHA : BETA, f2 = t.f2, vi = t.lang === "vi";
      var o = { turn: v.turn, tilt: v.tilt, cx: 170, cy: 152, scale: 29 };
      var all = S.molecule({ atoms: atoms, bonds: BONDS.map(function (b) { return [b[0], b[1], 1]; }) }, o, f2);
      var c = S.place(atoms[5].slice(1), o), q = S.place(atoms[7].slice(1), o), far = Math.hypot(q.x - c.x, q.y - c.y) || 1;
      var r = 0.36 * o.scale, x = (q.x - c.x) / far, y = (q.y - c.y) / far, free = far > r * (c.f + q.f);
      if (free) all.push({ z: (c.z + q.z) / 2 + 0.001, svg: '<line x1="' + f2(c.x + r * c.f * x) + '" y1="' + f2(c.y + r * c.f * y) + '" x2="' + f2(q.x - r * q.f * x) + '" y2="' + f2(q.y - r * q.f * y) + '" stroke="' + ink + '" stroke-width="6"/>' });
      all.push({ z: c.z + 0.001, svg: '<circle cx="' + f2(c.x) + '" cy="' + f2(c.y) + '" r="' + f2(r * c.f) + '" fill="' + GREEN + '"/>' });
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      out += '<circle cx="334" cy="22" r="7" fill="' + GREEN + '"/><text class="lab" x="347" y="26">' + (vi ? "carbon số 1" : "carbon 1") + "</text>";
      out += '<line x1="327" y1="46" x2="341" y2="46" stroke="' + ink + '" stroke-width="6"/><text class="lab" x="347" y="50">' + (vi ? "liên kết ra OH" : "bond to its OH") + "</text>";
      return out + '<text class="lab" x="12" y="26" style="fill:' + ink + '">' + (vi ? (alpha ? "dạng α" : "dạng β") : alpha ? "α form" : "β form") + "</text>";
    },
  };
})());
