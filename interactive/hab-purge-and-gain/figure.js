/* T4, chapter 4: the gain of the plant and the flow of the loop against the purge; see figure.yaml. */
chbFigure("hab-purge-and-gain", (function () {
  var W = 460, H = 290, GAIN = "#0F766E", ROUND = "#6D28D9", Y0 = 246, Y1 = 48, LEFT = [40, 215], RIGHT = [270, 445];
  function text(x, y, s, side, colour) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '" style="font-size:12px' + (colour ? ";fill:" + colour : "") + '">' + s + "</text>"; }
  function line(x1, y1, x2, y2, look) { return '<line class="axis" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" style="' + (look || "") + '"/>'; }
  function rest(p, once) { return 1 - (1 - once / 100) * (1 - p / 100); }
  function panel(box, top, step, f, p, colour) {
    var out = "", path = [], n, x, y;
    function X(q) { return box[0] + (box[1] - box[0]) * q / 10; }
    function Y(q) { return Y0 - (Y0 - Y1) * q / top; }
    for (n = 0; n <= top; n += step) out += line(box[0], Y(n), box[1], Y(n), "stroke-opacity:" + (n ? 0.2 : 1)) + text(box[0] - 6, Y(n) + 4, String(n), "end");
    out += line(box[0], Y1, box[0], Y0);
    for (n = 0; n <= 10; n += 2) out += line(X(n), Y0, X(n), Y0 + 4) + text(X(n), Y0 + 17, String(n));
    for (n = 0; n <= 40; n++) path.push(X(n / 4).toFixed(1) + " " + Y(f(n / 4)).toFixed(1));
    x = X(p); y = Y(f(p));
    out += '<path d="M' + path.join(" L") + '" fill="none" stroke="' + colour + '" stroke-width="2.4"/>' + line(x, Y0, x, y, "stroke-dasharray:3 3;stroke-opacity:0.6");
    return out + '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="5" fill="' + colour + '"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { var d = rest(v.purge, v.once), s = v.once / d; return { share: s, flow: 1 / d, lost: 100 - s, say: v.purge === 0 ? "shut" : v.purge <= 3 ? "small" : "big" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += text(8, 32, vi ? "thành ammonia, %" : "becomes ammonia, %", "start", GAIN) + text(W - 8, 32, vi ? "dòng vào, lần khí mới" : "flow, times the fresh gas", "end", ROUND);
      out += panel(LEFT, 100, 20, function (p) { return v.once / rest(p, v.once); }, v.purge, GAIN) + panel(RIGHT, 20, 5, function (p) { return 1 / rest(p, v.once); }, v.purge, ROUND);
      return out + text(W / 2, 14, vi ? v.once + " % phản ứng trong một lượt" : v.once + " % react in one pass") + text(W / 2, Y0 + 35, vi ? "dòng xả, % của khí chưa phản ứng" : "purge, % of the gas that did not react");
    },
  };
})());
