/* S2, chapter 2: four plates with ice in a window, on a table, in a cellar and in a refrigerator, and a clock. The side of a block falls
   evenly to nothing in LAST hours, as left_after() of figs/S2/_s2_02.py has it; the puddle has the water that the block has lost, and
   its smallest size is one that the eye can see. */
chbFigure("four-places", (function () {
  var LAST = [2, 4, 8, 12], WALL = ["#FFF6E3", "#FFF6E3", "#C0C5CF", "#F8FCFE"], FLOOR = ["#E8BE8B", "#E8BE8B", "#D3D6DC", "#DCE9F1"];
  var W = 128, H = 186, TOP = 96;

  function side(k, t) { return Math.max(0, 1 - t / LAST[k]); }

  function rect(x, y, w, h, r, fill, line, wide) {
    return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="' + r + '" fill="' + fill + '" stroke="' + line + '" stroke-width="' + wide + '"/>';
  }

  function oval(x, y, rx, ry, fill, line, wide) {
    return '<ellipse cx="' + x + '" cy="' + y + '" rx="' + rx.toFixed(1) + '" ry="' + ry.toFixed(1) + '" fill="' + fill + '" stroke="' + line + '" stroke-width="' + wide + '"/>';
  }

  function path(points, fill, line, wide) {
    return '<path d="M' + points.map(function (p) { return p[0].toFixed(1) + " " + p[1].toFixed(1); }).join("L") + (fill === "none" ? "" : "Z") + '" fill="' + fill + '" stroke="' + line + '" stroke-width="' + wide + '"/>';
  }

  function clock(x, y, r, hour) {
    var s = oval(x, y, r, r, "#FFFFFF", "#23262E", 3), h = Math.PI * hour / 6;
    for (var k = 0; k < 12; k += 1) {
      var t = Math.PI * k / 6, q = k % 3 ? 0.82 : 0.7;
      s += path([[x + q * r * Math.sin(t), y - q * r * Math.cos(t)], [x + 0.9 * r * Math.sin(t), y - 0.9 * r * Math.cos(t)]], "none", "#23262E", k % 3 ? 1.5 : 2.5);
    }
    return s + path([[x, y], [x + 0.46 * r * Math.sin(h), y - 0.46 * r * Math.cos(h)]], "none", "#23262E", 5) + path([[x, y], [x, y - 0.7 * r]], "none", "#23262E", 3);
  }

  function place(k, x) {                                     // the wall behind the plate
    var s = "", i, j;
    if (k === 0) {
      s = rect(x + 34, TOP + 14, 60, 74, 3, "#D3EDF9", "#7A4B22", 5) + oval(x + 79, TOP + 33, 9, 9, "#FFD447", "#E8A317", 2);
      s += path([[x + 64, TOP + 16], [x + 64, TOP + 86]], "none", "#7A4B22", 3) + path([[x + 36, TOP + 51], [x + 92, TOP + 51]], "none", "#7A4B22", 3);
    } else if (k === 1) {
      s = rect(x + 34, TOP + 26, 60, 46, 2, "#FFFFFF", "#7A4B22", 3) + path([[x + 40, TOP + 66], [x + 40, TOP + 50], [x + 56, TOP + 57], [x + 70, TOP + 46], [x + 88, TOP + 54], [x + 88, TOP + 66]], "#8CC27A", "none", 0);
    } else if (k === 2) {
      for (i = 0; i < 4; i += 1) for (j = 0; j < 3; j += 1) s += rect(x + 5 + 40 * j + (i % 2 ? 10 : 0), TOP + 6 + 24 * i, i % 2 && j === 2 ? 26 : 36, 20, 4, "#CDD1D9", "#9AA1AF", 1.5);
    } else {
      s = path([[x + 4, TOP + 50], [x + W - 4, TOP + 50]], "none", "#8FA3B3", 4) + rect(x + 26, TOP + 18, 20, 30, 5, "#F26157", "#9C2620", 2) + rect(x + 76, TOP + 16, 26, 32, 8, "#FBF4E6", "#55585F", 2);
    }
    return s;
  }

  function ice(x, y, q) {                                    // a block that gets round corners as it gets small
    var w = 27 * q, h = 40 * q, d = 12 * q, r = q > 0.95 ? 1 : 3 + 5 * q;
    return '<g stroke-width="' + r.toFixed(1) + '">' + path([[x - w, y], [x + w - d, y], [x + w, y - d], [x + w, y - h - d], [x - w + d, y - h - d], [x - w, y - h]], "#D3EDF9", "#4C93B5", (r + 3).toFixed(1)) + "</g>"
      + path([[x - w, y], [x + w - d, y], [x + w, y - d], [x + w, y - h - d], [x - w + d, y - h - d], [x - w, y - h]], "#D3EDF9", "#D3EDF9", r.toFixed(1))
      + path([[x + w - d, y], [x + w, y - d], [x + w, y - h - d], [x + w - d, y - h]], "#B9DFF1", "none", 0)
      + path([[x - w, y - h], [x + w - d, y - h], [x + w, y - h - d], [x - w + d, y - h - d]], "#EFF9FE", "none", 0);
  }

  return {
    view: "0 0 540 290",
    model: function (v) {
      var t = Math.round(v.hours), n = 0, k;
      for (k = 0; k < 4; k += 1) if (side(k, t) > 0) n += 1;
      return { blocks: n, hour: (7 + t) % 12 + 1, say: t === 0 ? "start" : ["cellar", "cellar", "table", "window", "wet"][n] };
    },
    draw: function (v) {
      var t = Math.round(v.hours), s = clock(270, 46, 40, (7 + t) % 12 + 1), k;
      for (k = 0; k < 4; k += 1) {
        var x = 5 + 134 * k, q = side(k, t), gone = t ? Math.max(0.68, Math.sqrt(1 - q * q * q)) : 0;
        s += rect(x, TOP, W, H, 10, WALL[k], "none", 0) + place(k, x) + rect(x, TOP + 104, W, H - 104, 10, FLOOR[k], "none", 0) + rect(x, TOP, W, H, 10, "none", "#C9B99C", 2);
        s += oval(x + 64, TOP + 150, 58, 25, "#FFFFFF", "#5B6472", 2);
        if (gone > 0) s += oval(x + 64, TOP + 150, 50 * gone, 20 * gone, "#A9DBF2", "#4C93B5", 2);
        if (q > 0) s += ice(x + 64, TOP + 158, q);
      }
      return '<g stroke-linejoin="round" stroke-linecap="round">' + s + "</g>";
    },
  };
})());
