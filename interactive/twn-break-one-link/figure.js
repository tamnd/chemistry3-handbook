/* T4, chapter 13: an invented town of eight firms, one of them rests; see figure.yaml. */
chbFigure("twn-break-one-link", (function () {
  var W = 440, H = 300, BW = 118, BH = 30, MASS = "#475569", STEAM = "#B91C1C", WARM = "#1D4ED8", STOP = "#BE123C";
  var EN = ["", "ammonia plant", "acid plant", "power station", "urea works", "drinks works", "paper mill", "greenhouses", "board works"];
  var VI = ["", "xưởng ammonia", "xưởng acid", "nhà máy điện", "xưởng urê", "xưởng nước ngọt", "xưởng giấy", "nhà kính", "xưởng tấm ốp"];
  var AT = [null, [8, 34], [8, 108], [8, 246], [314, 88], [314, 34], [314, 160], [8, 178], [314, 246]];
  var NEED = { 4: ["ammonia", "gas", "steam"], 5: ["gas"], 6: ["steam"], 7: ["warm"], 8: ["gypsum"] };
  function text(x, y, s, side, look) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '"' + (look ? ' style="' + look + '"' : "") + ">" + s + "</text>"; }
  function box(x, y, w, h, ink, look) { return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h.toFixed(1) + '" fill="' + ink + '" ' + (look || "") + "/>"; }

  function sources(second) { return { ammonia: [1], gas: [1], steam: second ? [2, 3] : [2], warm: [2], gypsum: [3] }; }
  function stopped(v) {
    var from = sources(v.second), out = {};
    Object.keys(NEED).forEach(function (k) {
      if (Number(k) !== v.rest && NEED[k].some(function (x) { return from[x].every(function (q) { return q === v.rest; }); })) out[k] = true;
    });
    return out;
  }
  function line(points, ink, on) {
    var end = points[points.length - 1], out = '<path d="M' + points.map(function (p) { return p[0] + " " + p[1]; }).join("L") + '" fill="none" stroke="' + ink + '" stroke-width="2"' + (on ? "" : ' stroke-dasharray="4 4" stroke-opacity="0.55"') + "/>";
    return out + '<circle cx="' + end[0] + '" cy="' + end[1] + '" r="3.4" fill="' + ink + '"' + (on ? "" : ' fill-opacity="0.55"') + "/>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { var n = Object.keys(stopped(v)).length; return { stops: n, say: v.rest === 0 ? "none" : n === 0 ? "quiet" : n === 1 ? "one" : "many" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", name = vi ? VI : EN, down = stopped(v), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, a, dead, ink;
      function runs(k) { return k !== v.rest && !down[k]; }
      var fed = v.rest !== 2 || v.second === 1;
      out += box(214, 100, 9, 166, STEAM, 'fill-opacity="' + (fed ? 0.5 : 0.15) + '"');
      out += line([[126, 42], [314, 42]], "#925F00", runs(1) && runs(5)) + text(220, 36, vi ? "carbon dioxide" : "carbon dioxide");
      out += line([[126, 56], [290, 56], [290, 96], [314, 96]], MASS, runs(1) && runs(4)) + text(206, 72, vi ? "ammonia, carbon dioxide" : "ammonia, carbon dioxide");
      out += line([[126, 123], [214, 123]], STEAM, runs(2)) + text(170, 117, vi ? "hơi nước" : "steam");
      if (v.second) out += line([[126, 254], [214, 254]], STEAM, runs(3)) + text(170, 248, vi ? "hơi nước" : "steam");
      out += line([[223, 110], [314, 110]], STEAM, fed && runs(4)) + line([[223, 175], [314, 175]], STEAM, fed && runs(6)) + text(268, 190, vi ? "hơi nước" : "steam");
      out += line([[60, 138], [60, 178]], WARM, runs(2) && runs(7)) + text(68, 162, vi ? "nước ấm" : "warm water", "start");
      out += line([[126, 270], [314, 270]], MASS, runs(3) && runs(8)) + text(220, 286, vi ? "thạch cao" : "gypsum");
      for (k = 1; k <= 8; k++) {
        a = AT[k]; dead = !!down[k]; ink = dead ? STOP : MASS;
        out += '<rect class="bg" x="' + a[0] + '" y="' + a[1] + '" width="' + BW + '" height="' + BH + '"/>';
        out += '<rect x="' + a[0] + '" y="' + a[1] + '" width="' + BW + '" height="' + BH + '" fill="' + ink + '" fill-opacity="' + (k === v.rest ? 0 : 0.14) + '" stroke="' + ink + '" stroke-width="1.8"' + (k === v.rest ? ' stroke-dasharray="5 4"' : "") + "/>";
        out += text(a[0] + BW / 2, a[1] + 19, k + " " + name[k]);
        if (dead) out += '<path d="M' + (a[0] + 4) + " " + (a[1] - 5) + "l12 12m0 -12l-12 12" + '" stroke="' + STOP + '" stroke-width="3" fill="none"/>';
      }
      return out + text(8, 18, v.rest ? (vi ? "Xưởng có viền đứt nét đang nghỉ." : "The firm with the dashed edge rests.") : (vi ? "Mọi xưởng đều chạy." : "All firms run."), "start");
    },
  };
})());
