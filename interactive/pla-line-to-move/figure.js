/* T1, chapter 1: a dotted line round some of five boxes, and the streams that cross it; see figure.yaml. */
chbFigure("pla-line-to-move", (function () {
  var W = 480, H = 220, Y = 92, OCHRE = "#B45309", LINE = "#D9480F";
  var BOX = [["filter", "lọc"], ["push", "đẩy"], ["part", "tách"], ["mix", "trộn"], ["store", "trữ"]];
  /* A stream: from box, to box (0 is the world outside), English, Vietnamese. */
  var WAY = [[0, 1, "sea water", "nước biển"], [1, 0, "what the filter holds back", "thứ mà bể lọc giữ lại"], [1, 2, "clear sea water", "nước biển trong"],
    [2, 3, "sea water under pressure", "nước biển có áp suất"], [3, 0, "salty water", "nước mặn đậm"], [3, 4, "fresh water", "nước ngọt"],
    [0, 4, "minerals", "chất khoáng"], [4, 5, "drinking water", "nước uống"], [5, 0, "water to the town", "nước cho thành phố"]];
  function mid(k) { return 66 + 87 * (k - 1); }
  function sort(v) {
    var a = Math.round(Math.min(v.a, v.b)), b = Math.round(Math.max(v.a, v.b)), r = { a: a, b: b, ins: [], outs: [], hidden: [] };
    WAY.forEach(function (w, k) {
      var from = w[0] >= a && w[0] <= b, to = w[1] >= a && w[1] <= b;
      if (from && to) r.hidden.push(k); else if (to) r.ins.push(k); else if (from) r.outs.push(k);
    });
    return r;
  }
  function text(x, y, s, side, extra) { return '<text class="num" x="' + x + '" y="' + y + '" text-anchor="' + (side || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function names(list, vi) { return list.map(function (k) { return (k + 1) + " " + WAY[k][vi ? 3 : 2]; }).join(", "); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = sort(v);
      return { ins: r.ins.length, outs: r.outs.length, hidden: r.hidden.length, say: r.a === 1 && r.b === 5 ? "whole" : r.a === r.b ? "single" : "some" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", r = sort(v), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      BOX.forEach(function (b, k) {
        out += '<rect class="axis" x="' + (mid(k + 1) - 24) + '" y="' + (Y - 16) + '" width="48" height="32" style="stroke-width:1.4"/>' + text(mid(k + 1), Y + 4, b[vi ? 1 : 0], "middle", ' style="font-size:12px"');
      });
      WAY.forEach(function (w, k) {
        var up = k === 6, down = k === 1 || k === 4, p, q, d, ink = down ? OCHRE : "", cross = r.ins.indexOf(k) >= 0 || r.outs.indexOf(k) >= 0;
        var x = mid(down ? w[0] : w[1]);
        if (up) { p = [x, 14]; q = [x, Y - 16]; d = [x, 28]; }
        else if (down) { p = [x, Y + 16]; q = [x, 158]; d = [x, 138]; }
        else { p = [w[0] ? mid(w[0]) + 24 : 4, Y]; q = [w[1] ? mid(w[1]) - 24 : W - 6, Y]; d = [(p[0] + q[0]) / 2 - 2, Y]; }
        var paint = 'style="' + (ink ? "stroke:" + ink + ";" : "") + "stroke-width:" + (cross ? 2.4 : 1.2) + '"';
        out += '<line class="axis" x1="' + p[0] + '" y1="' + p[1] + '" x2="' + q[0] + '" y2="' + q[1] + '" ' + paint + "/>";
        out += '<path class="axis" d="' + (up || down ? "M" + (q[0] - 4) + " " + (q[1] - 7) + "L" + q[0] + " " + q[1] + "L" + (q[0] + 4) + " " + (q[1] - 7) : "M" + (q[0] - 7) + " " + (q[1] - 4) + "L" + q[0] + " " + q[1] + "L" + (q[0] - 7) + " " + (q[1] + 4)) + '" ' + paint + "/>";
        if (down) out += '<line class="axis" x1="' + (x - 8) + '" x2="' + (x + 8) + '" y1="159" y2="159" ' + paint + "/>";
        out += '<path class="bg" d="M' + d[0] + " " + (d[1] - 10) + 'l10 10l-10 10l-10 -10z"/><path class="axis" d="M' + d[0] + " " + (d[1] - 10) + 'l10 10l-10 10l-10 -10z"/>' + text(d[0], d[1] + 4, String(k + 1));
      });
      out += '<rect x="' + (mid(r.a) - 31) + '" y="48" width="' + (mid(r.b) - mid(r.a) + 62) + '" height="74" rx="9" fill="none" stroke="' + LINE + '" stroke-width="2.4" stroke-dasharray="2 4"/>';
      out += text(8, 184, (vi ? "Đi vào: " : "In: ") + names(r.ins, vi), "start", ' style="font-size:12px"');
      out += text(8, 204, (vi ? "Đi ra: " : "Out: ") + names(r.outs, vi), "start", ' style="font-size:12px"');
      return out;
    },
  };
})());
