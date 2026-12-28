/* E3, chapter 8: myoglobin with oxygen, one ball for each amino acid. The places are those of entry 1MBO in data/B1/haemoglobin-two-shapes,
   in angstroms from the middle of the chain, turned so that the start is the view of figs/E3/e3-08-myoglobin-in-space.py. */
chbFigure("myoglobin-in-space", (function () {
  var S = chbSpace, W = 440, H = 300, CHAIN = "#0F6868", RED = "#C81E1E", IRON = "#F59E0B", OXY = "#DC2626", NEAR = 5;
  var BALLS = [
    16.1, -11.1, -1.3, 16.4, -7.4, -0.3, 19.9, -6.7, 1.1, 20.3, -5.3, 4.5, 21.3, -2, 2.8, 18.1, -2, 0.8, 16, -2.7, 3.9, 17.7, 0.2, 5.7, 16.6,
    2.6, 2.8, 13, 1.4, 3, 12.8, 1.7, 6.8, 14.4, 5.1, 6.9, 11.8, 6.6, 4.6, 9, 4.6, 6.4, 10, 6.2, 9.8, 9.2, 9.5, 8, 5.8, 8.2, 6.9, 5.1, 7.5, 10.5,
    5.4, 11.1, 11.5, 2.1, 11.6, 9.6, 0.4, 8.3, 8.9, -3.1, 9.8, 8.3, -2, 12.5, 5.8, 0, 9.9, 3.9, -2.9, 7.5, 3.9, -5.2, 10, 2.5, -2.9, 11.2, -0.3,
    -2.2, 7.4, -1.2, -5.9, 6.4, -1.4, -6.9, 9.6, -3.3, -4.2, 9.1, -5.8, -5.4, 5.4, -6.3, -9, 6.4, -6.7, -8.3, 9.3, -9.1, -5.8, 7.4, -11.2, -7.8,
    4.1, -11.3, -11.4, 4.8, -10.7, -12.3, 1.1, -10.9, -10.6, 0.7, -7.5, -13.2, 2.9, -5.8, -16, 0.7, -6.8, -14.5, -2.1, -4.6, -15.4, 0.1, -1.6,
    -19, 0.2, -0.6, -17.9, 2.4, 2.2, -16.4, 5, -0.1, -18.2, 4.7, -3.5, -20.4, 7.7, -2.7, -17.4, 10.1, -3, -17.1, 11.7, -6.4, -14.7, 14.7, -6.2,
    -11.3, 15.1, -4.8, -12.5, 17.7, -2.2, -15.2, 15.2, -1, -12.5, 12.6, -0.6, -10.3, 15, 1.3, -13.1, 15.9, 3.7, -14, 12.3, 4.6, -12.9, 11.4,
    8.1, -13.8, 7.7, 7.5, -11.5, 7.6, 4.4, -8.7, 9.1, 6.5, -9.3, 6.3, 9.1, -9.1, 3.5, 6.5, -5.8, 5.1, 5.2, -4.4, 4.7, 8.7, -5.6, 1, 8.7, -3.8,
    0.3, 5.4, -0.5, 2, 6.3, -0.4, 0.5, 9.8, -0.7, -3.1, 8.3, 1.9, -2.2, 5.6, 4.3, -0.9, 8.1, 4, -4, 10.3, 4.9, -6.1, 7.2, 7.9, -3.9, 6.2, 9.5,
    -4, 9.6, 9.6, -7.8, 9.4, 12.2, -7.5, 6.6, 10.7, -10.3, 4.4, 9.7, -12.6, 7.4, 6.1, -11.6, 7.1, 4.3, -15, 6.7, 2, -14.4, 9.7, 1.1, -10.9, 8.8,
    0.4, -11.6, 5.1, -1.8, -14.7, 5.6, -4.9, -12.9, 7, -4.5, -10.1, 4.5, -4.3, -12.2, 1.4, -7.2, -14.3, 2.7, -9.6, -11.4, 3.1, -8.4, -9.7, -0.1,
    -8.8, -12.8, -2.2, -12, -14.1, -0.8, -13.9, -11.3, 1, -12.9, -8.1, -0.9, -12, -9.6, -4.2, -9, -7.5, -5, -7.1, -8.4, -8.1, -3.3, -8.5, -7.8,
    -3.1, -5.7, -10.5, -4.9, -3.3, -8.1, -2.2, -4.1, -5.6, 0.3, -3, -8.3, -1.7, 0.2, -8.6, -1.6, 1.1, -4.9, 2.1, 0.3, -5, 2.6, 2.9, -7.7, 0.5,
    5.4, -5.6, 2.7, 4.8, -2.4, 5.8, 5.4, -4.4, 4.4, 8.6, -6, 3.4, 10.1, -2.6, 6.6, 9.1, -0.9, 8.5, 11, -3.7, 6.2, 14, -3.3, 6.7, 14.3, 0.4,
    10.3, 13.1, 1.1, 12.5, 13.9, -1.9, 15.7, 14.2, 0.1, 15.4, 10.8, 1.5, 13.7, 9.3, -1.5, 16.4, 9.4, -4.1, 16.7, 6.7, -6.8, 18.4, 4.2, -4.6,
    15.6, 4.4, -2, 13, 4.3, -4.8, 14.5, 1.1, -6.2, 14.6, -0.4, -2.7, 10.9, 0.5, -2, 9.9, -0.9, -5.3, 11.6, -4.2, -4.4, 9.9, -4.4, -1.1, 6.5,
    -3.8, -2.7, 7.2, -6.4, -5.3, 8.1, -9, -2.6, 4.8, -8.1, -0.9, 3, -8.7, -4.2, 4.8, -11.9, -5.1, 4, -13.5, -1.7, 0.4, -12.4, -1.8, 0.1, -13.7,
    -5.4, 1.3, -17.1, -4.2, -1.5, -17.3, -1.6, -4.1, -16.2, -4.1, -2.9, -19, -6.4, -3.4, -21.5, -3.7, -6.9, -20.3, -3, -7.8, -20.2, -6.8, -8.1,
    -16.4, -7.3, -4.5, -15.7, -8.7, -4.9, -11.9, -9.3];
  var HAEM = [[-7.22, -3.44, 1.73], [-9.75, -3.76, 4.18], [-4.83, -3.62, 4.15], [-4.81, -2.87, -0.64], [-9.71, -3.11, -0.5]];                       // the iron, then four corners of the ring
  var GUEST = [[-7.2, -1.66, 2.13], [-7.58, -0.92, 1.25]];
  function paler(hex, s) {
    return "#" + [1, 3, 5].map(function (k) { var c = parseInt(hex.substr(k, 2), 16); return ("0" + Math.round(c + s * (255 - c)).toString(16)).slice(-2); }).join("");
  }
  // The balls that stand between the reader and the iron: nearer to the eye, and less than 5 angstroms beside the line of sight
  function hidden(v) {
    var fe = S.view(HAEM[0], v.turn, v.tilt), n = 0;
    for (var k = 0; k < BALLS.length; k += 3) {
      var q = S.view([BALLS[k], BALLS[k + 1], BALLS[k + 2]], v.turn, v.tilt);
      if (q[2] > fe[2] && Math.hypot(q[0] - fe[0], q[1] - fe[1]) < NEAR) n++;
    }
    return n;
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var n = hidden(v);
      return { cover: n, bond: Math.hypot(HAEM[0][0] - GUEST[0][0], HAEM[0][1] - GUEST[0][1], HAEM[0][2] - GUEST[0][2]), say: n <= 1 ? "open" : n <= 6 ? "some" : "deep" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 165, cy: 150, scale: 5.6 }, vi = t.lang === "vi", all = [], f2 = t.f2, last = null;
      var place = function (p) { return S.place(p, o, true); };
      for (var k = 0; k < BALLS.length; k += 3) {
        var q = place([BALLS[k], BALLS[k + 1], BALLS[k + 2]]), s = Math.max(0.1, Math.min(0.78, 0.44 - q.z / 50));
        if (k) all.push({ z: (q.z + last.z) / 2 - 0.4, svg: '<line x1="' + f2(last.x) + '" y1="' + f2(last.y) + '" x2="' + f2(q.x) + '" y2="' + f2(q.y) + '" stroke="' + paler(CHAIN, s) + '" stroke-width="3.5"/>' });
        all.push({ z: q.z, svg: '<circle cx="' + f2(q.x) + '" cy="' + f2(q.y) + '" r="6" stroke="#fff" stroke-width="0.8" fill="' + paler(CHAIN, s) + '"/>' });
        last = q;
      }
      var h = HAEM.map(place), g = GUEST.map(place);      // drawn after the chain, as if the balls in front were glass
      all.push({ z: 90, svg: '<path d="M' + h.slice(1).map(function (p) { return f2(p.x) + " " + f2(p.y); }).join("L") + 'Z" fill="' + RED + '" fill-opacity="0.65" stroke="' + RED + '" stroke-width="1.5" stroke-linejoin="round"/>' });
      [[h[0], IRON, 5], [g[0], OXY, 4.5], [g[1], OXY, 4.5]].forEach(function (r) {
        all.push({ z: 91 + r[0].z / 100, svg: '<circle cx="' + f2(r[0].x) + '" cy="' + f2(r[0].y) + '" r="' + r[2] + '" fill="' + r[1] + '" stroke="#fff" stroke-width="1"/>' });
      });
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      [[CHAIN, vi ? "một amino acid" : "an amino acid"], [RED, vi ? "vòng haem" : "the haem ring"], [IRON, vi ? "sắt" : "iron"], [OXY, "oxygen"]].forEach(function (r, i) {
        out += '<circle cx="332" cy="' + (62 + 24 * i) + '" r="6" fill="' + r[0] + '"/><text class="lab" x="345" y="' + (66 + 24 * i) + '">' + r[1] + "</text>";
      });
      return out;
    },
  };
})());
