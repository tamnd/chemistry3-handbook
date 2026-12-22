/* F3, chapter 4: the 100 results of the rod (Youden 1984, Table 6), in thousandths of a percent of magnesium. The switch
   turns the cards over, so that the round is seen, and the slider pushes the second round to the right. The first round stands
   on the axis, the second hangs from it. The still picture is figs/F3/f3-04-list-and-order.py. */
chbFigure("list-and-order", (function () {
  var W = 400, H = 262, READ = "#4C7391", LATER = "#8A5A00", GREY = "#6b6b6b";
  var FIRST = [
    76, 71, 70, 67, 71, 65, 67, 71, 66, 68, 69, 71, 68, 71, 66, 68, 71, 69, 70, 68,
    73, 69, 68, 69, 70, 70, 65, 67, 67, 64, 73, 75, 69, 72, 69, 69, 72, 63, 69, 69,
    70, 66, 68, 68, 64, 70, 69, 67, 69, 67];
  var SECOND = [
    67, 66, 65, 66, 65, 67, 67, 67, 63, 68, 66, 62, 66, 66, 65, 66, 67, 67, 65, 68,
    70, 68, 66, 67, 68, 65, 68, 69, 73, 68, 63, 69, 67, 68, 66, 65, 82, 63, 66, 66,
    69, 64, 63, 64, 67, 65, 64, 64, 68, 69];
  var X0 = 14, X1 = 388, MID = 132, LOW = 61, HIGH = 87, TALL = 10;

  function X(v) { return X0 + (X1 - X0) * (v - LOW) / (HIGH - LOW); }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor, colour) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' +
      (colour ? ' style="' + ink("fill", colour) + '"' : "") + ">" + s + "</text>";
  }
  function mean(a) { return a.reduce(function (s, x) { return s + x; }, 0) / a.length; }
  function scatter(a) {
    var m = mean(a);
    return Math.sqrt(a.reduce(function (s, x) { return s + (x - m) * (x - m); }, 0) / (a.length - 1));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var moved = SECOND.map(function (x) { return x + v.push; }), gap = mean(FIRST) - mean(moved);
      return { gap: gap / 1000, all: scatter(FIRST.concat(moved)) / 1000,
        say: !v.turned ? "shuffled" : Math.abs(gap) < 0.05 ? "fit" : gap > 0 ? "left" : "right" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", pile = {};
      function card(x, k, down, colour) {
        var y = down ? MID + 1 + k * TALL : MID - (k + 1) * TALL;
        out.push('<rect x="' + t.f2(X(x) - 5.4) + '" y="' + t.f2(y) + '" width="10.8" height="' + (TALL - 1.4) + '" style="' + ink("fill", colour) + ';fill-opacity:0.75"/>');
      }
      function lay(a, down, push, colour, key) {
        a.forEach(function (x) { var k = pile[key + x] = (pile[key + x] || 0) + 1; card(x + push, k - 1, down, colour); });
      }
      if (v.turned) {
        lay(FIRST, false, 0, READ, "a");
        lay(SECOND, true, v.push, LATER, "b");
        [[mean(FIRST), MID, 20], [mean(SECOND) + v.push, MID, 236]].forEach(function (q) {
          out.push('<line stroke-dasharray="4 3" x1="' + t.f2(X(q[0])) + '" y1="' + q[1] + '" x2="' + t.f2(X(q[0])) + '" y2="' + q[2] + '" style="stroke:var(--ink, #1a1a1a)"/>');
        });
        out.push(text("lab", X1, 40, vi ? "lượt thứ nhất" : "first round", "end", READ));
        out.push(text("lab", X1, 222, vi ? "lượt thứ hai" : "second round", "end", LATER));
      } else {
        // The shuffled heap is as high as 15 cards, so it stands on a lower line than the two sorted heaps.
        FIRST.concat(SECOND.map(function (x) { return x + v.push; })).forEach(function (x) {
          var key = x.toFixed(1), k = pile[key] = (pile[key] || 0) + 1;
          out.push('<rect x="' + t.f2(X(x) - 5.4) + '" y="' + t.f2(212 - k * TALL) + '" width="10.8" height="' + (TALL - 1.4) + '" style="' + ink("fill", GREY) + ';fill-opacity:0.6"/>');
        });
        out.push(text("lab", X1, 40, vi ? "đã xáo trộn" : "shuffled", "end"));
      }
      var axis = v.turned ? MID : 212;
      out.push('<line class="axis" x1="' + X0 + '" y1="' + axis + '" x2="' + X1 + '" y2="' + axis + '"/>');
      [62, 66, 70, 74, 78, 82, 86].forEach(function (k) {
        out.push('<line class="tick" x1="' + t.f2(X(k)) + '" y1="240" x2="' + t.f2(X(k)) + '" y2="243"/>');
        out.push(text("num", X(k), 253, t.num(k / 1000, 3)));
      });
      out.push(text("lab", X0, 14, vi ? "magnesium tìm được (%)" : "magnesium found (%)", "start"));
      return out.join("");
    },
  };
})());
