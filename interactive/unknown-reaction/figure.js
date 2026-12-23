/* P4, chapter 15: six questions for an invented reaction A + B -> C + D, one after the other; see figure.yaml. The colours are those of the
   volume (figs/P4/_p4.py). */
chbFigure("unknown-reaction", (function () {

  var W = 460, H = 226;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function dot(x, y, r, hex, extra) { return '<circle r="' + r.toFixed(2) + '" ' + ink("fill", hex) + ' cx="' + x.toFixed(2) + '" cy="' + y.toFixed(2) + '"' + (extra || "") + "/>"; }
  // a plane with axes: box = [left, top, right, bottom], x and y from the first to the last tick
  function plane(out, box, xs, ys, xname, yname, t, digits, xn, yn) {
    var x0 = xs[0], x1 = xs[xs.length - 1], y0 = ys[0], y1 = ys[ys.length - 1];
    function X(x) { return box[0] + (box[2] - box[0]) * (x - x0) / (x1 - x0); }
    function Y(y) { return box[3] - (box[3] - box[1]) * (y - y0) / (y1 - y0); }
    ys.forEach(function (y) { if (y !== y0) out.push(line("grid", box[0], Y(y), box[2], Y(y))); out.push(text("num", box[0] - 6, Y(y) + 3.5, yn ? yn(y) : t.num(y, digits || 0), "end")); });
    xs.forEach(function (x) { if (x !== x0) out.push(line("grid", X(x), box[1], X(x), box[3])); out.push(text("num", X(x), box[3] + 14, xn ? xn(x) : t.num(x, 0))); });
    out.push(line("axis", box[0], box[3], box[2] + 8, box[3]), line("axis", box[0], box[3], box[0], box[1] - 8));
    out.push(text("lab", box[2] + 8, box[3] + 30, xname, "end"), text("lab", box[0] + 6, box[1] - 5, yname, "start"));
    return { X: X, Y: Y, curve: function (f, a, b, hex, w) {
      var pts = [], i, x;
      for (i = 0; i <= 120; i++) { x = a + (b - a) * i / 120; pts.push(t.f2(X(x)) + "," + t.f2(Y(f(x)))); }
      return '<polyline fill="none" stroke-width="' + w + '" ' + ink("stroke", hex) + ' points="' + pts.join(" ") + '"/>';
    } };
  }
  function box(x, y, w, h, hex, o) { return '<rect x="' + x.toFixed(2) + '" y="' + y.toFixed(2) + '" width="' + Math.max(0, w).toFixed(2) + '" height="' + Math.max(0, h).toFixed(2) + '" fill-opacity="' + o + '" ' + ink("fill", hex) + "/>"; }
  var RUNS = [[100, 0, 0.02], [200, 0, 0.02], [100, 100, 0.0067], [200, 100, 0.01], [400, 100, 0.0133], [100, 200, 0.004]];
  // the constant of the fall by the list A = I + C, I + B -> D, with k1 = 0.0200 1/s and q = 2; b and c in mmol/L
  function fall(b, c) { return 0.02 * b / (b + 2 * c); }
  function model(v) { var k = fall(v.b, v.c); return { list: k, side: k + 2e-5 * v.b, say: "s" + v.step }; }

  return {
    view: "0 0 " + W + " " + H,
    model: model,
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi";
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      var f, i, cols = { a: "#1D4ED8", b: "#B45309", h: "#86198F", n: "#0F6868", o: "#BE123C" };
      function say(x, y, s, hex, anchor) { out.push(text("lab", x, y, s, anchor || "start", hex ? " " + ink("fill", hex) : "")); }
      function ring(x, y) { return '<circle r="3.6" stroke-width="1.4" ' + ink("stroke", cols.a) + ' fill-opacity="0" cx="' + x.toFixed(2) + '" cy="' + y.toFixed(2) + '"/>'; }
      say(16, 18, (vi ? "Câu hỏi " : "Question ") + v.step + (vi ? " trong 6 (phản ứng tưởng tượng)" : " of 6 (an invented reaction)"), cols.h);
      if (v.step === 1) {
        f = plane(out, [60, 44, 300, 184], [0, 0.5, 1], [0, 0.4, 0.8], "[A], mmol/L", vi ? "độ hấp thụ" : "absorbance", t, 1, function (x) { return t.num(x, 1); });
        out.push(f.curve(function (x) { return 0.8 * x; }, 0, 1, cols.a, 1.4));
        [0.25, 0.5, 0.75, 1].forEach(function (x) { out.push(ring(f.X(x), f.Y(0.8 * x))); });
        say(320, 90, vi ? "màu xanh là của A" : "the blue belongs to A", cols.a);
      } else if (v.step === 2) {
        f = plane(out, [60, 44, 300, 184], [0, 50, 100], [-2, -1, 0], "<tspan class=\"it\">t</tspan>, s", "ln([A]/[A]₀)", t, 0);
        out.push(f.curve(function (x) { return -0.02 * x; }, 0, 100, cols.a, 1.4));
        [0, 20, 40, 60, 80, 100].forEach(function (x) { out.push(ring(f.X(x), f.Y(-0.02 * x))); });
        say(320, 90, vi ? "đường thẳng: bậc một" : "a straight line: order one", cols.a);
      } else if (v.step === 3) {
        f = plane(out, [60, 44, 420, 160], [0, 6], [0, 0.01, 0.02], "", "<tspan class=\"it\">k</tspan>′, 1/s", t, 2, function () { return ""; });
        RUNS.forEach(function (r, i) {
          out.push(box(f.X(i + 0.2), f.Y(r[2]), 36, 160 - f.Y(r[2]), r[1] ? cols.o : cols.n, 0.55));
          out.push(text("num", f.X(i + 0.5), 176, String(r[0])), text("num", f.X(i + 0.5), 192, String(r[1])));
        });
        say(52, 176, "B", cols.a, "end"); say(52, 192, "C", cols.b, "end");
        say(240, 212, vi ? "mmol/L lúc đầu" : "mmol/L at the start", "", "middle");
      } else if (v.step === 4) {
        [[70, vi ? "Danh sách 1: một bước" : "List 1: one step", "A + B → C + D", vi ? "chết: khi không có C, B không làm gì" : "dead: with no C, B does nothing", cols.o], [146, vi ? "Danh sách 2: ngã rẽ" : "List 2: a fork", "A ⇌ I + C,   I + B → D", vi ? "còn lại: C kéo I về, B đưa I đi tiếp" : "left: C takes I back, B takes it on", cols.n]].forEach(function (r) {
          out.push(box(16, r[0] - 24, 428, 66, r[4], 0.1)); say(28, r[0] - 6, r[1], r[4]); say(230, r[0] - 6, r[2]); say(28, r[0] + 26, r[3]);
        });
      } else if (v.step === 5) {
        (vi ? ["Ấm hơn: khi không có C, đường phải dốc", "Thêm C lúc đầu: chậm hơn (đã thấy)", "Ánh sáng: không được làm gì, nếu A tự tách", "Chất ẩn I: có bắt được nó không?"] : ["Warmth: with no C the slope must be steep", "C at the start: slower (seen)", "Light: must do nothing, if A opens by itself", "The hidden I: can somebody catch it?"]).forEach(function (s, i) {
          out.push(box(28, 40 + 40 * i, 16, 16, i === 1 ? cols.n : cols.h, i === 1 ? 0.6 : 0.12)); say(56, 53 + 40 * i, s);
        });
      } else {
        f = plane(out, [60, 44, 330, 184], [0, 100, 200, 300, 400, 500], [0, 0.01, 0.02, 0.03], "[B], mmol/L", "<tspan class=\"it\">k</tspan>′, 1/s", t, 2);
        out.push(f.curve(function (b) { return fall(Math.max(b, 1e-9), v.c); }, 0, 500, cols.n, 2));
        out.push(f.curve(function (b) { return fall(Math.max(b, 1e-9), v.c) + 2e-5 * b; }, 0, 500, cols.o, 2));
        out.push(line("ref", f.X(v.b), f.Y(m.list), f.X(v.b), f.Y(m.side)), dot(f.X(v.b), f.Y(m.list), 3.6, cols.n), dot(f.X(v.b), f.Y(m.side), 3.6, cols.o));
        say(340, 80, vi ? "có đường phụ" : "with a side road", cols.o); say(340, 120, vi ? "không có" : "without it", cols.n);
      }
      return out.join("");
    },
  };
})());
