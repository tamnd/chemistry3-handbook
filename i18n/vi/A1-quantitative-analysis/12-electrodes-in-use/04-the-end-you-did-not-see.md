---
title: Điểm cuối mà bạn không thấy
source: content/A1-quantitative-analysis/12-electrodes-in-use/04-the-end-you-did-not-see.md
source_hash: 485087d2
translator: agent:vi-2026-12
reviewed_by: ""
---

Cà phê đã lấy mất trang cuối của cuốn sổ. Còn lại là bảy điểm ở đoạn gần như nằm ngang của đường cong (@fig:elc-lost-page). Một cái thước đặt dọc theo chúng chẳng chỉ đến chỗ nào có ích, vì đường cong uốn đi. Trước khi vứt trang giấy, hãy hỏi: đoạn nằm ngang ấy *biết* gì về điểm cuối?

::: figure fig:elc-lost-page {fig=a1-12-curve-with-a-lost-page width=0.98}
Một acid yếu với một base, cho đến 90 phần trăm của điểm cuối. Phần còn lại của trang đã mất. Được tính ra cho một acid có $\mathrm{p}K_\mathrm{a}$ 4,76.
:::

## Điểm nào cũng biết điểm cuối {#sec:elc-every-point}

Hãy bắt đầu với một lượng acid yếu HA. Mỗi giọt base biến một phần của nó thành $\ce{A-}$. Khi bạn đã thêm thể tích $V$ thì lượng $\ce{A-}$ tỉ lệ với $V$. Phần HA còn lại tỉ lệ với $V_\mathrm{e} - V$, trong đó $V_\mathrm{e}$ là thể tích ở điểm cuối. Đó là con số chúng ta tìm, và nó có mặt trong mọi điểm của đường cong, kể từ giọt đầu tiên.

pH cho bạn biết tỉ số của hai lượng ấy:
$$ 10^{-\mathrm{pH}} = K_\mathrm{a}\, \frac{[\ce{HA}]}{[\ce{A-}]} = K_\mathrm{a}\, \frac{V_\mathrm{e} - V}{V}. $$

Bây giờ hãy nhân với $V$. Chỉ thế thôi.
$$ V \cdot 10^{-\mathrm{pH}} = K_\mathrm{a}\,(V_\mathrm{e} - V) $$ {#eq:elc-gran}

Bên trái là một thứ bạn tính được từ mỗi điểm trên trang giấy của mình. Bên phải là một đường thẳng theo $V$. Nó đi xuống, và nó về đến 0 ở chỗ $V = V_\mathrm{e}$. Cái đường uốn cong đã biến mất (@fig:elc-make-straight).

::: figure fig:elc-make-straight {fig=a1-12-make-it-straight width=1}
Từ pH đến một đường thẳng trong ba bước, sau 5, 10 và 15 mL của 20 mL. Ở bước cuối, các cột thấp dần như lượng acid còn lại, và một cái thước tìm ra điểm cuối.
:::

(Có lẽ bạn đã gặp đường thẳng này rồi, ở cuối bài thực hành với số liệu của Chương 5. Ở đó nó là một mẹo. Ở đây bạn học xem có thể tin nó đến đâu.)

Chúng ta đã làm gì? pH là một logarit, nên ta gỡ logarit ra. Tỉ số có $V$ ở dưới vạch phân số, nên ta nhân với $V$. Và còn điều thứ ba giấu trong phương trình. Nước đến từ burette làm cả hai dạng loãng đi như nhau, nên nó tự triệt tiêu.

::: definition def:elc-gran-plot (Đồ thị Gran) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Đồ thị Gran** vẽ theo thể tích đã thêm một đại lượng được tính từ mỗi điểm của một phép chuẩn độ và tỉ lệ với phần còn lại trước điểm cuối. Các điểm của nó nằm trên một đường thẳng, và đường thẳng ấy gặp trục ở điểm cuối.
:::

Đồ thị này mang tên nhà hoá học Thuỵ Điển Gunnar Gran, người đã tìm ra nó vào khoảng năm 1950 [@wikipediagran2026; @gran1952]. Bạn không cần máy tính để dùng nó. Đó chính là ý hay của nó, vì hồi ấy không ai có máy tính.

## Bốn điểm và một cái thước {#sec:elc-gran}

::: example ex:elc-gran (Điểm cuối từ bốn điểm)
Trên trang giấy còn đọc được bốn dòng:

| $V$, mL | pH | $10^{-\mathrm{pH}}$, $10^{-6}$ | $V \cdot 10^{-\mathrm{pH}}$, $10^{-6}$ mL |
| --- | --- | --- | --- |
| 12,00 | 4,936 | 11,59 | 139,1 |
| 14,00 | 5,128 | 7,447 | 104,3 |
| 16,00 | 5,362 | 4,345 | 69,5 |
| 18,00 | 5,714 | 1,932 | 34,8 |

Cột cuối giảm 34,8 sau mỗi 2,00 mL. Sau 18,00 mL còn lại 34,8, vậy là thêm 2,00 mL nữa: điểm cuối ở 20,00 mL.

Độ dốc là một món quà. Nó chính là $K_\mathrm{a}$: $34{,}8 \times 10^{-6}/2{,}00 = 1{,}74 \times 10^{-5}$, vậy $\mathrm{p}K_\mathrm{a} = 4{,}76$.
:::

::: figure fig:elc-gran-line {fig=a1-12-gran-line interactive=gran-slider width=0.98}
Bốn điểm của ví dụ sau phép tính. Cái thước gặp trục ở 20,00 mL. Trên bản mạng, bạn che từng điểm một và cho máy đo một sai số nhỏ, rồi xem chỗ cắt dịch đi.
:::

Hãy nhìn lại lời dự đoán của bạn ở mấy trang đầu. Điểm cuối đã được tìm ra, và không ai nhìn thấy nó. Tốt đến đâu? Các điểm của ví dụ được tính ra, nên chúng nằm đúng trên đường thẳng. Các điểm thật thì không. Giả sử máy đo sai cùng 0,05 ở tất cả các điểm. Khi đó mỗi tích sai đi cùng một số lần, 1,12. Đường thẳng dốc hơn hoặc thoải hơn, và nó xoay *quanh chỗ cắt*. Điểm cuối ở nguyên chỗ cũ. Vậy một điểm 0 sai của điện cực, thứ sẽ làm hỏng mọi pH, ở đây không gây hại gì. Chỉ $K_\mathrm{a}$ phải chịu sai số.

Một *độ dốc* sai thì gây hại, vì nó tạo ra ở mỗi điểm một sai số khác. Và độ phân tán cũng gây hại. Một sai số 0,02 là 5 phần trăm của một tích. Gần điểm cuối các tích đều nhỏ, và 5 phần trăm của một số nhỏ thì trên giấy chẳng là bao. Vì thế những điểm cuối cùng trước điểm cuối gánh lấy đường thẳng. Những điểm đầu ở xa, và sai số của chúng là những cái đòn bẩy dài.

## Một đường cong không có vách đứng {#sec:elc-boric}

Với một vách đứng rõ ràng, bạn chẳng cần đến những điều này. Vậy hãy lấy một trường hợp không có vách nào.

Boric acid yếu, $\mathrm{p}K_\mathrm{a} = 9{,}24$. Khi bạn thêm một base, pH bò lên và cứ thế bò tiếp. Không chất màu nào đổi màu ở một giọt. Năm 1955, Vincent Bower và Roger Bates đo các dung dịch đệm của boric acid ở Cục Tiêu chuẩn Quốc gia của Hoa Kỳ. Họ ghi lại mỗi pH từ 8,0 đến 10,2 cần bao nhiêu sodium hydroxide 0,1 mol/L, cho 50 mL boric acid 0,1 mol/L [@bower1955]. Điểm cuối phải ở 50,0 mL. Cái bảng dừng ở 46,2 mL.

::: figure fig:elc-boric {fig=a1-12-boric-acid-1955 width=0.98}
Boric acid với sodium hydroxide năm 1955. Bên trái: pH, và không có vách đứng ở đâu cả. Bên phải: tám điểm cuối sau phép tính, và cái thước. Đường thẳng gặp trục ở 50,0 mL. Số liệu từ [@bower1955].
:::

@fig:elc-boric có tám điểm cuối của bảng dưới dạng một đồ thị Gran. Đường thẳng tốt nhất qua chúng gặp trục ở 50,04 mL. pH đo được cho một điểm cuối mà không con mắt nào thấy, đến một phần mười phần trăm.

Đó có phải là may mắn không? Có một chút. Các tác giả nói rằng pH của họ có thể lệch 0,02. Nếu sai số này chạy đều từ $-0{,}02$ ở điểm thứ nhất trong tám điểm đến $+0{,}02$ ở điểm cuối cùng, hoặc ngược lại, thì chỗ cắt dịch đi 0,6 mL. Vậy hãy viết 50,0 mL kèm một phần trăm bên cạnh, và hãy vui vì con số nhỏ. Bạn tự làm phép tính này ở @lab:elc-gran-ruler.

## Chỗ đường thẳng uốn cong {#sec:elc-bends}

Nếu những điểm cuối cùng tốt như thế thì sao không lấy cả 23 điểm? Hãy nhìn @fig:elc-bends.

::: figure fig:elc-bends {fig=a1-12-where-the-line-bends width=0.98}
Tất cả 23 điểm của bảng sau phép tính. Đường thẳng là đường qua tám điểm cuối. Những điểm đầu nằm cao hẳn phía trên nó. Số liệu từ [@bower1955].
:::

Những điểm đầu rời khỏi đường thẳng. Nếu bạn đặt một cái thước qua tám điểm đầu, nó gặp trục ở 35 mL, và đó là chuyện vô lí. Vậy @eq:elc-gran không đúng ở đó. Nó đã giả sử điều gì? Rằng HA biến thành $\ce{A-}$ và không thành gì khác. Boric acid không ngoan ngoãn đến thế. Trên chừng 0,025 mol/L, các phân tử của nó ghép với các ion borate thành những ion lớn hơn, chẳng hạn những ion có ba nguyên tử boron [@wikipediaborate2026]. Trong bình có 0,05 mol/L. Một phân tử boric acid đã ghép với borate nhường proton của nó dễ hơn một phân tử bơi một mình. Vì thế pH thấp hơn công thức của chúng ta nói, và tích thì cao hơn. Về sau, khi phần lớn boric acid đã được dùng hết, chỉ còn ít bạn chơi cho trò này.

Ethanoic acid thì uốn cong lúc đầu vì một lí do khác. Một phần của nó đã phân li trước khi giọt đầu tiên đến. Ở đó công thức có $V = 0$ và không chờ đợi chút $\ce{A-}$ nào. Cả hai loại acid còn uốn cong một lần nữa ở những điểm cuối cùng: lúc ấy pH cao đến mức một phần hydroxide từ burette vẫn tự do và không biến đổi acid nào. Với boric acid ở 46,2 mL, phần ấy là chừng 0,2 mL.

Vậy một đồ thị Gran có một đoạn tốt, và bạn *nhìn thấy* được nó: đó là đoạn thẳng. Đấy là ưu điểm lớn nhất của nó. Một đường cong giấu lỗi của mình, còn một đường thẳng thì phơi ra.

## Bằng độ dốc hay bằng đường thẳng {#sec:elc-slopes}

Có một cách cũ hơn để tìm một điểm cuối mà không cần chất màu. Bạn đi qua vách đứng bằng những bước nhỏ và tìm chỗ đường cong dốc nhất. Muốn thế, bạn vẽ độ dốc theo thể tích, và nó có một đỉnh. Có người vẽ độ dốc của độ dốc và tìm chỗ nó bằng 0 (@fig:elc-slopes).

::: figure fig:elc-slopes {fig=a1-12-first-and-second-slope width=0.98}
Một phép chuẩn độ, hai con đường đến điểm cuối. Bên trái và ở giữa: độ dốc thứ nhất có một đỉnh và độ dốc thứ hai cắt mức 0. Bên phải: đồ thị Gran. Các chấm rỗng là những điểm mà con đường ấy không dùng. Được tính ra, với một độ phân tán của pH bằng 0,01 được thêm vào.
:::

Con đường bằng độ dốc dùng vài điểm trong vách đứng và bỏ đi các điểm khác. Nó cần các điểm ấy ở sát nhau, và việc lấy hiệu làm độ phân tán lớn lên. Nó không cần công thức nào và dùng được cho mọi phản ứng. Con đường bằng đường thẳng dùng nhiều điểm ở trước vách đứng, và nó hoàn toàn không cần vách. Nhưng nó cần đúng công thức. Khi vách cao, cả hai khớp với nhau. Khi acid yếu hoặc dung dịch loãng, các độ dốc không có gì để bám vào, còn đường thẳng thì vẫn có.

Nước mưa là một trường hợp như thế. Acid trong nước mưa loãng đến mức không chất màu nào đổi màu cho rõ. Charles Ophardt đã mô tả cho sinh viên một phép chuẩn độ nước mưa và tuyết bằng một burette, một máy đo pH và đồ thị của Gran [@ophardt1985].

::: check chk:elc-find-the-end
@fig:elc-check-end có bốn điểm của một acid yếu sau phép tính.

1. Hãy đặt một cái thước lên các điểm. Điểm cuối ở đâu?
2. Điểm ở 6 mL nằm hơi cao hơn cái thước. Bạn có dùng nó không?
3. Có người quên nhân với $V$ và vẽ $10^{-\mathrm{pH}}$ theo $V$. Nó có về đến 0 ở điểm cuối không? Nó có thẳng không?
4. Máy đo được đặt bằng một dung dịch đệm sai, và mọi giá trị pH đều thấp đi 0,10. Điểm cuối ra sao?
:::

::: figure fig:elc-check-end {fig=a1-12-check-find-the-end width=0.98}
Dùng cho phần kiểm tra. Bốn điểm của một phép chuẩn độ acid yếu. Các con số do chúng tôi đặt ra.
:::
