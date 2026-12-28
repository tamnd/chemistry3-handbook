/* I3, chapter 13: two rounds of the exchange with propene. The colour of a carbon atom says from which molecule it came. See figure.yaml. */
chbFigure("dance-of-the-square", (function () {
  var W = 480, H = 316, INK = "#64748B", HUE = ["#0F766E", "#1D4ED8", "#B45309"];                    // the start on the metal, the first guest, the second guest
  var AT = { M: [112, 104], a: [112, 212], b: [222, 212], g: [222, 104] }, OUT = { a: [-46, 34], b: [46, 34], g: [46, -34] };

  // a half is [has a methyl group, molecule it came from]. The guest lays its equal half beside the half of the metal.
  function round(held, who, over) {
    var b = [held[0], who], g = [!held[0], who];
    return { a: held, b: b, g: g, kept: over ? g : held, left: over ? [held, b] : [g, b] };
  }
  function both(v) {
    var one = round([false, 0], 1, v.first === 1);
    return [one, round(one.kept, 2, v.second === 1)];
  }
  function word(x, y, s, side, hue) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (side || "middle") + '"' + (hue ? ' style="fill:' + hue + '"' : "") + ">" + s + "</text>"; }
  function ball(p, r, hue, s) {
    return '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="' + r + '" style="fill:var(--paper, #ffffff)"/><circle cx="' + p[0] + '" cy="' + p[1] + '" r="' + r + '" style="fill:' + hue + ";fill-opacity:0.22;stroke:" +
      hue + ';stroke-width:2.2"/>' + word(p[0], p[1] + 5, s);
  }
  function lines(p, q, n) {                                     // one or two lines from middle to middle
    var d = Math.hypot(q[0] - p[0], q[1] - p[1]), w = [(q[1] - p[1]) / d, (p[0] - q[0]) / d];
    return (n === 1 ? [0] : [-4, 4]).map(function (s) {
      return '<line x1="' + (p[0] + s * w[0]).toFixed(1) + '" y1="' + (p[1] + s * w[1]).toFixed(1) + '" x2="' + (q[0] + s * w[0]).toFixed(1) + '" y2="' + (q[1] + s * w[1]).toFixed(1) + '" style="stroke:' + INK +
        ';stroke-width:3"/>';
    }).join("");
  }
  function name(pair) { return pair[0][0] && pair[1][0] ? "but-2-ene" : pair[0][0] || pair[1][0] ? "propene" : "ethene"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = both(v), k = v.step % 4, over = [v.first, v.second][v.step > 4 ? 1 : 0] === 1;
      var fresh = (v.step >= 4 ? v.first : 0) + (v.step >= 8 ? v.second : 0);
      var word = v.step === 0 ? "alone" : k === 1 ? "guest" : k === 2 ? "square" : k === 3 ? (over ? "over" : "back") : (over ? "fresh" : "same");
      return { count: k === 0 || k === 2 ? 14 : 16, fresh: fresh, say: word, rounds: r };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k = v.step % 4, r = m.rounds[v.step > 4 ? 1 : 0];
      var over = [v.first, v.second][v.step > 4 ? 1 : 0] === 1, who = { a: r.a, b: r.b, g: r.g }, show, bonds;
      if (k === 0) {                                            // the metal with its half and nobody else
        who = { a: v.step === 0 ? [false, 0] : r.kept }; show = ["a"]; bonds = [["M", "a", 2]];
      } else {
        show = ["a", "b", "g"];
        bonds = k === 2 ? [["M", "a", 1], ["a", "b", 1], ["b", "g", 1], ["g", "M", 1]] : k === 3 && over ? [["M", "g", 2], ["a", "b", 2]] : [["M", "a", 2], ["b", "g", 2]];
      }
      bonds.forEach(function (b) { out.push(lines(AT[b[0]], AT[b[1]], b[2])); });
      show.forEach(function (s) {
        if (!who[s][0]) return;
        var p = AT[s], q = [p[0] + OUT[s][0], p[1] + OUT[s][1]], hue = HUE[who[s][1]];
        out.push('<line x1="' + p[0] + '" y1="' + p[1] + '" x2="' + (p[0] + 0.72 * OUT[s][0]) + '" y2="' + (p[1] + 0.72 * OUT[s][1]) + '" style="stroke:' + hue + ';stroke-width:3"/>');
        out.push(word(q[0], q[1] + (OUT[s][1] > 0 ? 11 : -2), "CH\u2083", "middle", hue));
      });
      show.forEach(function (s) { out.push(ball(AT[s], 23, HUE[who[s][1]], who[s][0] ? "CH" : "CH\u2082")); });
      out.push(ball(AT.M, 25, INK, "M"));
      out.push(word(167, 30, [vi ? "kim loại và nửa của nó" : "the metal and its half", vi ? "propene đến" : "propene comes", vi ? "hình vuông" : "the square",
        over ? (vi ? "mở sang phía kia" : "opens the other way") : (vi ? "mở ngược lại" : "opens the way it came")][k]));
      out.push('<rect x="300" y="42" width="172" height="222" rx="6" style="fill:none;stroke:' + INK + ';stroke-width:1.4"/>', word(386, 30, vi ? "đã rời đi" : "has left"));
      [4, 8].forEach(function (s, i) {
        var y = 92 + 104 * i, pair = m.rounds[i].left;
        if (v.step < s) { out.push(word(386, y + 8, "?")); return; }
        out.push(lines([350, y], [422, y], 2));
        [350, 422].forEach(function (x, j) { out.push(ball([x, y], 19, HUE[pair[j][1]], pair[j][0] ? "CH" : "CH\u2082")); });
        [[350, -1], [422, 1]].forEach(function (x, j) {
          if (pair[j][0]) out.push(word(x[0], y - 25, "CH\u2083", "middle", HUE[pair[j][1]]));
        });
        out.push(word(386, y + 42, name(pair) + ([v.first, v.second][i] === 1 ? (vi ? ", mới" : ", new") : (vi ? ", như cũ" : ", as before"))));
      });
      out.push(word(12, 302, vi ? "từ lúc đầu" : "from the start", "start", HUE[0]), word(210, 302, vi ? "khách thứ nhất" : "first guest", "middle", HUE[1]),
        word(468, 302, vi ? "khách thứ hai" : "second guest", "end", HUE[2]));
      return out.join("");
    },
  };
})());
