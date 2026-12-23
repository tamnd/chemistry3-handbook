/* F5, chapter 5: the constants of an enzyme from bags of 18 runs, drawn one after the other. The 300 pairs were computed before, with
   figs/F5/_f5_05.py, from the readings of Frere and others (2023, data/P4/frere-enzyme) and with the die of the chapter, seed 1921. See
   figure.yaml. The still twin is in figs/F5/f5-05-runs.py. */
chbFigure("bag-of-runs", (function () {
  var W = 460, H = 280, BLUE = "#1D4ED8", ORANGE = "#B3471B", K = 30.2, V = 0.551, UK = 0.45, UV = 0.004;
  // K_M in nmol/L and V in 0.0001 micromol/(L s), one pair after the other
  var BAGS = [
    33797, 6007, 27806, 5256, 30619, 5577, 28531, 5333, 29239, 5487, 35331, 5925, 30764, 5611, 32400, 5694, 35405, 6026, 29988, 5528,
    28859, 5344, 30727, 5515, 33172, 5798, 30351, 5508, 27107, 5275, 29025, 5314, 27162, 5207, 30053, 5531, 28989, 5414, 31043, 5575,
    32838, 5770, 33557, 5712, 30761, 5568, 32979, 5834, 29667, 5397, 32402, 5788, 34374, 5913, 30536, 5567, 30341, 5513, 33524, 5786,
    30588, 5528, 29866, 5531, 33026, 5767, 30499, 5577, 29409, 5380, 32217, 5761, 31087, 5591, 32956, 5885, 29543, 5410, 23603, 4819,
    28578, 5376, 30675, 5600, 27724, 5287, 32105, 5683, 29079, 5413, 33624, 5944, 28184, 5295, 27703, 5267, 32132, 5663, 28368, 5378,
    29685, 5538, 31545, 5640, 29491, 5413, 27654, 5184, 29832, 5522, 25428, 5013, 26638, 5127, 30267, 5525, 31241, 5660, 32397, 5741,
    27805, 5283, 34439, 5930, 27261, 5204, 31537, 5679, 31991, 5586, 33562, 5787, 28384, 5320, 33615, 5867, 31537, 5536, 26609, 5107,
    30656, 5537, 31756, 5736, 27129, 5214, 28815, 5346, 33537, 5915, 31486, 5640, 30937, 5606, 30715, 5553, 31841, 5638, 26720, 5122,
    30096, 5506, 26687, 5139, 29384, 5445, 28318, 5306, 32553, 5635, 26814, 5115, 29133, 5378, 30236, 5501, 31023, 5577, 29273, 5320,
    31359, 5673, 25959, 5141, 28447, 5299, 29983, 5484, 28711, 5345, 30294, 5465, 30734, 5471, 33435, 5909, 31436, 5657, 31476, 5603,
    29890, 5449, 30474, 5499, 33804, 5904, 28544, 5305, 29407, 5367, 28874, 5403, 30077, 5553, 29259, 5436, 28654, 5323, 30984, 5606,
    31311, 5588, 31464, 5656, 30112, 5424, 30003, 5492, 27793, 5246, 30813, 5550, 33220, 5828, 25922, 5088, 33158, 5770, 27939, 5275,
    28178, 5328, 33502, 5797, 33085, 5818, 28614, 5283, 29478, 5450, 30976, 5594, 33833, 5907, 32534, 5802, 36065, 6134, 29708, 5529,
    32360, 5622, 27606, 5267, 30564, 5515, 30653, 5511, 26259, 5104, 24028, 4868, 28024, 5262, 29641, 5379, 29175, 5470, 29516, 5489,
    31625, 5661, 29913, 5509, 31733, 5612, 27714, 5251, 30067, 5445, 29110, 5357, 27696, 5221, 30782, 5501, 25276, 4977, 29877, 5456,
    32400, 5780, 30256, 5551, 32332, 5626, 35484, 6072, 32409, 5802, 29512, 5436, 31431, 5574, 28740, 5378, 28298, 5283, 30288, 5567,
    27485, 5187, 26777, 5130, 34676, 5959, 29232, 5400, 29680, 5432, 32650, 5657, 33406, 5859, 27584, 5271, 34950, 5976, 29128, 5337,
    32743, 5714, 32084, 5704, 31460, 5674, 31115, 5592, 31981, 5605, 29909, 5419, 33329, 5847, 29565, 5416, 27086, 5219, 30036, 5553,
    32233, 5677, 33065, 5819, 28952, 5242, 31159, 5583, 31801, 5598, 33093, 5690, 29253, 5407, 27219, 5149, 32095, 5708, 30427, 5569,
    30650, 5592, 28196, 5332, 32193, 5707, 30169, 5526, 31281, 5617, 30575, 5658, 31159, 5638, 30270, 5554, 33038, 5784, 35223, 6001,
    35349, 5952, 28925, 5419, 30264, 5463, 33529, 5889, 29568, 5400, 31494, 5598, 32376, 5687, 29849, 5443, 28890, 5435, 30777, 5642,
    30427, 5559, 30018, 5490, 33768, 5903, 30588, 5507, 35544, 5925, 26862, 5207, 35995, 6020, 29337, 5297, 31491, 5707, 30702, 5531,
    27578, 5208, 33901, 5904, 27052, 5227, 32206, 5721, 28063, 5267, 29436, 5425, 29606, 5495, 28299, 5273, 26873, 5183, 33070, 5723,
    25428, 5025, 25050, 4944, 30255, 5510, 30509, 5499, 29823, 5430, 29881, 5477, 28670, 5253, 29992, 5516, 28536, 5301, 33173, 5773,
    29520, 5334, 34855, 5805, 27358, 5143, 28824, 5410, 31917, 5613, 32197, 5785, 35849, 5985, 27243, 5236, 27076, 5226, 28232, 5351,
    28333, 5269, 32488, 5750, 26384, 5126, 28218, 5320, 33483, 5810, 30307, 5578, 28822, 5292, 30384, 5487, 34305, 5820, 29418, 5418,
    31347, 5660, 27765, 5282, 32703, 5823, 31804, 5632, 28897, 5355, 29288, 5388, 28862, 5323, 27538, 5247, 30723, 5536, 29359, 5441,
    28815, 5420, 28744, 5409, 27794, 5278, 31560, 5664, 28442, 5314, 29755, 5486, 26186, 5088, 29351, 5392, 33012, 5731, 30117, 5556,
    33796, 5883, 29262, 5390, 30980, 5614, 30708, 5532, 31083, 5525, 29526, 5444, 30463, 5605, 28321, 5311, 29116, 5359, 34921, 6004,
    27951, 5340, 27873, 5259, 30198, 5389, 28345, 5338, 30586, 5523, 26865, 5153, 30255, 5449, 31437, 5591, 27582, 5268, 32809, 5722];
  function bag(i) { return [BAGS[2 * i] / 1000, BAGS[2 * i + 1] / 10000]; }
  function scatter(n, j) {
    var m = 0, s = 0, i;
    if (n < 2) return 0;
    for (i = 0; i < n; i++) m += bag(i)[j] / n;
    for (i = 0; i < n; i++) s += Math.pow(bag(i)[j] - m, 2);
    return Math.sqrt(s / (n - 1));
  }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  // a plane with axes: box = [left, top, right, bottom], x and y from the first to the last tick; dx and dy are the decimals of the ticks
  function plane(out, box, xs, ys, xname, yname, dx, dy, t) {
    var x0 = xs[0], x1 = xs[xs.length - 1], y0 = ys[0], y1 = ys[ys.length - 1];
    function X(x) { return box[0] + (box[2] - box[0]) * (x - x0) / (x1 - x0); }
    function Y(y) { return box[3] - (box[3] - box[1]) * (y - y0) / (y1 - y0); }
    ys.forEach(function (y) { if (y !== y0) out.push(line("grid", box[0], Y(y), box[2], Y(y))); out.push(text("num", box[0] - 6, Y(y) + 3.5, t.num(y, y ? dy : 0), "end")); });
    xs.forEach(function (x) { if (x !== x0) out.push(line("grid", X(x), box[1], X(x), box[3])); out.push(text("num", X(x), box[3] + 14, t.num(x, x ? dx : 0))); });
    out.push(line("axis", box[0], box[3], box[2] + 8, box[3]), line("axis", box[0], box[3], box[0], box[1] - 8));
    out.push(text("lab", box[2] + 8, box[3] + 30, xname, "end"), text("lab", box[0] + 6, box[1] - 5, yname, "start"));
    // a curve through points; it breaks where it leaves the plane
    function path(pts, hex, w, extra) {
      var parts = [[]];
      pts.forEach(function (p) {
        if (p[1] >= y0 && p[1] <= y1 && p[0] <= x1) parts[parts.length - 1].push(X(p[0]).toFixed(2) + "," + Y(p[1]).toFixed(2));
        else if (parts[parts.length - 1].length) parts.push([]);
      });
      return parts.map(function (q) { return q.length > 1 ? '<polyline fill="none" stroke-width="' + w + '" ' + ink("stroke", hex) + (extra || "") + ' points="' + q.join(" ") + '"/>' : ""; }).join("");
    }
    return { X: X, Y: Y, path: path, inside: function (y) { return y >= y0 && y <= y1; } };
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { uk: scatter(v.bags, 0), uv: scatter(v.bags, 1), say: v.bags < 2 ? "first" : v.bags < 30 ? "few" : "many" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", f, i, b;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      f = plane(out, [44, 26, 420, 232], [22, 26, 30, 34, 38], [0.45, 0.5, 0.55, 0.6, 0.65], '<tspan class="it">K</tspan><tspan font-size="75%" dy="3">M</tspan><tspan dy="-3"> (µmol/L)</tspan>',
        '<tspan class="it">V</tspan> (µmol/(L s))', 0, 2, t);
      for (i = 0; i < v.bags; i++) { b = bag(i); out.push('<circle r="2" fill-opacity="0.65" ' + ink("fill", BLUE) + ' cx="' + f.X(b[0]).toFixed(1) + '" cy="' + f.Y(b[1]).toFixed(1) + '"/>'); }
      out.push(line("", f.X(K - UK), f.Y(V), f.X(K + UK), f.Y(V), ' stroke-width="3" ' + ink("stroke", ORANGE)), line("", f.X(K), f.Y(V - UV), f.X(K), f.Y(V + UV), ' stroke-width="3" ' + ink("stroke", ORANGE)));
      b = bag(v.bags - 1);
      out.push('<circle r="5.5" fill="none" stroke-width="1.8" stroke="currentColor" cx="' + f.X(b[0]).toFixed(1) + '" cy="' + f.Y(b[1]).toFixed(1) + '"/>');
      out.push(text("lab", 54, 44, (vi ? "túi " : "bag ") + v.bags + ": " + t.num(b[0], 1) + (vi ? " và " : " and ") + t.num(b[1], 3), "start"));
      out.push(text("lab", 414, 222, vi ? "dấu cộng: ± của chương trình" : "small cross: the ± of the program", "end", " " + ink("fill", ORANGE)));
      return out.join("");
    },
  };
})());
