/* F4, chapter 7: the second arrow of the step of a proton, put by the reader. The same table as in
   figs/F4/f4-07-push-the-pair.py. The drawing is flat, and the lengths are choices for the drawing. */
chbFigure("push-the-pair", (function () {
  var W = 420, H = 190, S = 52, X0 = 98, Y0 = 92;
  var AT = { Me: [-0.866, -0.5], C: [0, 0], O2: [0, 1], O: [0.866, -0.5], H: [1.732, 0], Ob: [3.6, 0], Hb: [4.6, 0] };
  var TAILS = { 1: ["O", "H"], 2: ["C", "O"], 3: ["C", "O2"] }, HEADS = { 1: "O", 2: "H", 3: "C" };

  function around(tail, head) {
    var n = { O: 8, H: 4, C: 8, O2: 8 };
    TAILS[tail].forEach(function (a) { n[a] -= 2; });
    n[HEADS[head]] += 2;
    return n;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var tail = Math.round(v.tail), head = Math.round(v.head), n = around(tail, head);
      return { o: n.O, h: n.H, c: n.C, say: tail !== 1 ? "old" : head === 1 ? "good" : head === 2 ? "back" : "carbon" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function place(p) { return [X0 + S * p[0], Y0 - S * p[1]]; }
      function line(a, b, shift, from, to) {
        var p = place(AT[a]), q = place(AT[b]), size = Math.hypot(q[0] - p[0], q[1] - p[1]);
        var ux = (q[0] - p[0]) / size, uy = (q[1] - p[1]) / size;
        out.push('<line class="line" x1="' + t.f2(p[0] + from * ux - shift * uy) + '" y1="' + t.f2(p[1] + from * uy + shift * ux) +
          '" x2="' + t.f2(q[0] - to * ux - shift * uy) + '" y2="' + t.f2(q[1] - to * uy + shift * ux) + '"/>');
      }
      function atom(a, text, anchor) {
        var p = place(AT[a]);
        out.push('<text class="lab" x="' + t.f2(p[0]) + '" y="' + t.f2(p[1] + 5) + '" style="font-size:15px" text-anchor="' +
          (anchor || "middle") + '">' + text + "</text>");
      }
      function pair(a, angle) {
        var p = place(AT[a]), r = angle * Math.PI / 180, x = p[0] + 13 * Math.cos(r), y = p[1] - 13 * Math.sin(r);
        [1, -1].forEach(function (s) {
          out.push('<circle class="fill-ink" cx="' + t.f2(x + 3.2 * s * Math.sin(r)) + '" cy="' + t.f2(y + 3.2 * s * Math.cos(r)) +
            '" r="1.7"/>');
        });
      }
      // A curved arrow with a full head: a quadratic curve from p to q that bends by the vector b.
      function arrow(p, q, b, name) {
        var mx = (p[0] + q[0]) / 2 + 2 * b[0], my = (p[1] + q[1]) / 2 + 2 * b[1], a = Math.atan2(q[1] - my, q[0] - mx), wing = "";
        [2.65, -2.65].forEach(function (w) {
          wing += " M" + t.f2(q[0]) + " " + t.f2(q[1]) + " L" + t.f2(q[0] + 8 * Math.cos(a + w)) + " " + t.f2(q[1] + 8 * Math.sin(a + w));
        });
        out.push('<path class="' + name + '" fill="none" d="M' + t.f2(p[0]) + " " + t.f2(p[1]) + " Q" + t.f2(mx) + " " + t.f2(my) +
          " " + t.f2(q[0]) + " " + t.f2(q[1]) + wing + '"/>');
      }
      line("C", "Me", 0, 10, 12); line("C", "O", 0, 10, 12); line("C", "O2", 3, 10, 12); line("C", "O2", -3, 10, 12);
      line("O", "H", 0, 12, 11); line("Ob", "Hb", 0, 12, 11);
      atom("C", "C"); atom("O2", "O"); atom("O", "O"); atom("H", "H"); atom("Ob", "O"); atom("Hb", "H");
      out.push('<text class="lab" x="' + t.f2(place(AT.Me)[0] + 6) + '" y="' + t.f2(place(AT.Me)[1] + 7) +
        '" style="font-size:15px" text-anchor="end">CH₃</text>');
      out.push('<text class="lab" x="' + t.f2(place(AT.Ob)[0] + 13) + '" y="' + t.f2(place(AT.Ob)[1] - 11) + '" style="font-size:15px">−</text>');
      pair("O2", 150); pair("O2", 30); pair("O", -125); pair("O", -50); pair("Ob", 180); pair("Ob", 90); pair("Ob", -90);
      var h = place(AT.H), b = place(AT.Ob);
      arrow([b[0] - 18, b[1] - 2], [h[0] + 11, h[1] - 5], [0, -16], "muted");
      var tail = Math.round(v.tail), ends = TAILS[tail], p = place(AT[ends[0]]), q = place(AT[ends[1]]);
      var mid = [(p[0] + q[0]) / 2 + (tail === 3 ? 5 : 0), (p[1] + q[1]) / 2], to = place(AT[HEADS[Math.round(v.head)]]);
      var dx = to[0] - mid[0], dy = to[1] - mid[1], far = Math.hypot(dx, dy), goal = [to[0] - 11 * dx / far, to[1] - 11 * dy / far];
      // The curve bends to the outside of the molecule: below the two single bonds, to the right of the double
      // one, and above when it goes from the O-H bond to the carbon atom, past the oxygen atom.
      var side = tail === 3 ? [1, 0] : tail === 1 && m.say === "carbon" ? [-0.45, -0.9] : [0.45 * (tail === 1 ? 1 : -1), 0.9];
      goal = [goal[0] + 5 * side[0], goal[1] + 5 * side[1]];
      arrow([mid[0] + 3 * side[0], mid[1] + 3 * side[1]], goal, [13 * side[0], 13 * side[1]], m.say === "good" ? "path a" : "path");
      return out.join("");
    },
  };
})());
