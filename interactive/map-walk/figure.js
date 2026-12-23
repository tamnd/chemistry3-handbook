/* O1, chapter 14: the map with its 26 ways, and the shortest walks from one box to another. The geometry is that of figs/O1/_o1_14.py. */
chbFigure("map-walk", (function () {
  var W = 420, H = 282, PALE = "#B6BCC6";
  // The middle of each box and the colour of the ways that begin there. The tenth box is the door out of the map.
  var BOX = [[46.8, 106.6, "#4D7C0F"], [187.2, 106.6, "#1D4ED8"], [124.8, 198.7, "#B45309"], [187.2, 38, "#86198F"], [46.8, 264.2, "#86198F"], [296.4, 209.6, "#BE123C"], [291.7, 142.5, "#0F6868"], [193.4, 264.2, "#6B7280"], [386.9, 86.3, "#6B7280"], [32.8, 198.7, "#6B7280"]];
  // From, to, the line, and the numbers of the ways with their places.
  var WAYS = [
    [1, 3, "M56.5 118.1L114.7 186.7M113.1 180.2L114.7 186.7L108.6 184.1", [[1, 85.8, 152.6]]],
    [2, 3, "M186.3 122.9L140 191.3M145.8 188L140 191.3L140.9 184.7", [[2, 174.2, 140.8], [3, 166.8, 151.6], [4, 159.5, 162.5]]],
    [2, 6, "M195 122.5L279.6 202.3M277.3 196.1L279.6 202.3L273.3 200.4", [[5, 221, 147.1], [6, 230.5, 156], [7, 240.1, 165]]],
    [2, 7, "M218.7 117.4L259.7 131.5M255 126.8L259.7 131.5L253.1 132.4", [[8, 239.5, 124.6]]],
    [2, 1, "M154.4 106.6L80.2 106.6M86.1 109.6L80.2 106.6L86.1 103.6", [[9, 117, 106.6]]],
    [2, 9, "M220 103.3L353.5 89.7M347.3 87.4L353.5 89.7L347.9 93.3", [[10, 287, 96.5]]],
    [3, 2, "M125.7 182.3L172 114M166.2 117.2L172 114L171.1 120.6", [[11, 145.2, 153.6]]],
    [3, 6, "M158 194.5L263.4 201.2M257.7 197.9L263.4 201.2L257.3 203.8", [[12, 202.3, 197.3]]],
    [3, 8, "M140.6 206L185 248.3M182.7 242.1L185 248.3L178.6 246.4", [[13, 159.2, 223.8]]],
    [3, 10, "M92 198.7L64.6 198.7M70.5 201.6L64.6 198.7L70.5 195.7", [[14, 78, 198.7]]],
    [3, 3, "M105.5 208.9L105.5 227L131.7 227L131.7 210.5M128.7 216.4L131.7 210.5L134.6 216.4", [[15, 118.6, 227]]],
    [4, 2, "M187.2 49.8L187.2 94.1M190.2 88.2L187.2 94.1L184.2 88.2", [[16, 187.2, 65.7], [17, 187.2, 78.8]]],
    [4, 1, "M164.7 49L69.8 95.4M76.4 95.4L69.8 95.4L73.8 90.1", [[18, 117, 72.3]]],
    [4, 9, "M219.9 45.9L353.6 78.3M348.5 74L353.6 78.3L347.1 79.7", [[19, 287, 62.2]]],
    [4, 4, "M174.1 27.7L174.1 9.6L200.3 9.6L200.3 26.1M203.3 20.2L200.3 26.1L197.3 20.2", [[20, 187.2, 9.6]]],
    [5, 3, "M60.3 252.9L110.9 210.4M104.4 211.9L110.9 210.4L108.2 216.4", [[21, 85.8, 231.4]]],
    [6, 3, "M263.2 213.7L157.8 207M163.5 210.3L157.8 207L163.9 204.4", [[22, 218.9, 210.9]]],
    [6, 2, "M288.6 193.7L204 113.9M206.3 120.1L204 113.9L210.3 115.8", [[23, 253.1, 160.1]]],
    [6, 9, "M304.9 198L378 98.4M372.1 101.4L378 98.4L376.9 104.9", [[24, 341.6, 148]]],
    [6, 8, "M275.6 220.6L214.8 252.9M221.4 252.7L214.8 252.9L218.6 247.5", [[25, 244.9, 236.9]]],
    [7, 6, "M292.5 154.3L295.5 197.1M298.1 191L295.5 197.1L292.2 191.4", [[26, 294.1, 176]]]
  ];
  var NAMES = { en: ["alkane", "alkene", "haloalkane", "alkyne", "diene", "alcohol", "epoxide", "ether", "with C=O", "N, S or CN"],
    vi: ["alkane", "alkene", "haloalkane", "alkyne", "diene", "alcohol", "epoxide", "ether", "có C=O", "N, S, CN"] };
  // How many steps each box is from the start (or to it, if back is true), and by how many shortest walks.
  function steps(from, back) {
    var far = { }, many = { }, row = [from], next, d = 0;
    far[from] = 0; many[from] = 1;
    while (row.length) {
      next = []; d += 1;
      row.forEach(function (k) {
        WAYS.forEach(function (w) {
          var a = back ? w[1] : w[0], z = back ? w[0] : w[1];
          if (a !== k) return;
          if (far[z] === undefined) { far[z] = d; many[z] = 0; next.push(z); }
          if (far[z] === d) many[z] += many[k];
        });
      });
      row = next;
    }
    return { far: far, many: many };
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = steps(v.from), d = s.far[v.to];
      return { steps: d === undefined ? 0 : d, walks: d ? s.many[v.to] : 0, say: v.from === v.to ? "same" : d === undefined ? "none" : d === 1 ? "one" : s.many[v.to] === 1 ? "more" : "two" };
    },
    draw: function (v, m, t) {
      var names = NAMES[t.lang === "vi" ? "vi" : "en"], all = v.from === v.to, a = steps(v.from).far, z = steps(v.to, true).far, d = a[v.to];
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], on = {};
      function lit(w) { return all || (d !== undefined && a[w[0]] !== undefined && z[w[1]] !== undefined && a[w[0]] + 1 + z[w[1]] === d); }
      WAYS.forEach(function (w) { if (!all && lit(w)) { on[w[0]] = 1; on[w[1]] = 1; } });
      if (!all) { on[v.from] = 2; on[v.to] = 2; }
      [false, true].forEach(function (now) {
        WAYS.forEach(function (w) {
          if (lit(w) !== now) return;
          var ink = now ? BOX[w[0] - 1][2] : PALE;
          out.push('<path fill="none" stroke="' + ink + '" stroke-width="' + (now ? all ? 1.6 : 2.4 : 0.9) + '" d="' + w[2] + '"/>');
          w[3].forEach(function (s) {
            out.push('<circle class="bg" style="stroke:' + ink + '" cx="' + s[1] + '" cy="' + s[2] + '" r="6.6"/><text class="lab" style="stroke:none;font-size:8.6px;fill:' + ink + '" x="' + s[1] + '" y="' + (s[2] + 3) + '" text-anchor="middle">' + s[0] + "</text>");
          });
        });
      });
      BOX.forEach(function (b, i) {
        var w = i === 9 ? 59.3 : 62.4, h = on[i + 1], ink = h ? "#0F6868" : "#6B7280";
        out.push('<rect class="bg" style="stroke:' + ink + ";stroke-width:" + (h === 2 ? 2.6 : h ? 1.6 : 0.9) + '" x="' + t.f2(b[0] - w / 2) + '" y="' + t.f2(b[1] - 10.3) + '" width="' + w + '" height="20.6" rx="3"/>');
        if (h) out.push('<rect fill="#0F6868" fill-opacity="' + (h === 2 ? 0.16 : 0.06) + '" x="' + t.f2(b[0] - w / 2) + '" y="' + t.f2(b[1] - 10.3) + '" width="' + w + '" height="20.6" rx="3"/>');
        out.push('<text class="lab" style="stroke:none;font-size:10.5px" x="' + b[0] + '" y="' + t.f2(b[1] + 3.7) + '" text-anchor="middle">' + names[i] + "</text>");
      });
      return out.join("");
    },
  };
})());
