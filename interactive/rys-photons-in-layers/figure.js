/* P10, Chapter 5: a hundred photons fly into layers, each one half layer thick. Chance decides for each photon where it ends, from a fixed start; see figure.yaml. */
chbFigure("rys-photons-in-layers", (function () {
  var X0 = 70, W = 42, Y0 = 34, GAMMA = "#15803D", BETA = "#1D4ED8", WATER = "#1F6FB8";
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + ">" + words + "</text>"; }
  /* how deep each photon gets, counted in half layers: the logarithm of a number that chance draws */
  function deep(group) {
    var seed = 5000 + 7919 * group, k, out = [];
    for (k = 0; k < 103; k++) { seed = (seed * 16807) % 2147483647; if (k > 2) out.push(-Math.log(seed / 2147483647) / Math.LN2); }
    return out;
  }
  return {
    view: "0 0 476 290",
    model: function (v) {
      var left = 0;
      deep(v.group).forEach(function (d) { if (d >= v.layers) left += 1; });
      return { left: left, mean: 100 * Math.pow(0.5, v.layers), say: v.layers === 0 ? "none" : left === 0 ? "empty" : v.layers < 4 ? "many" : "few" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="476" height="290"/>', k;
      for (k = 0; k < v.layers; k++) out += '<rect x="' + (X0 + k * W) + '" y="' + (Y0 - 4) + '" width="' + W + '" height="207" fill="' + WATER + '" fill-opacity="' + (k % 2 ? 0.12 : 0.2) + '"/>' + text(X0 + (k + 0.5) * W, 252, k + 1, 'text-anchor="middle"');
      deep(v.group).forEach(function (d, i) {
        var y = f1(Y0 + 2 * i), stops = d < v.layers, x = stops ? X0 + d * W : 456;
        out += '<line x1="20" y1="' + y + '" x2="' + f1(x) + '" y2="' + y + '" stroke-width="0.9" style="' + ink("stroke", GAMMA) + '"/>';
        if (stops) out += '<circle cx="' + f1(x) + '" cy="' + y + '" r="1.7" style="' + ink("fill", BETA) + '"/>';
      });
      out += text(20, 20, vi ? "100 photon bay vào" : "100 photons fly in") + text(456, 20, m.left + (vi ? " photon đi qua" : " got through"), 'text-anchor="end"');
      return out + (v.layers ? text(X0, 276, vi ? "mỗi lớp dày bằng một bề dày giảm một nửa" : "each layer is one half layer thick") : text(20, 276, vi ? "không có lớp nào" : "no layer"));
    }
  };
})());
