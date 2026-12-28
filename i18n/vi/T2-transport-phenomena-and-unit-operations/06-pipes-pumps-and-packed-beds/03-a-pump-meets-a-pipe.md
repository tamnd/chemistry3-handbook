---
title: Bơm gặp ống
source: content/T2-transport-phenomena-and-unit-operations/06-pipes-pumps-and-packed-beds/03-a-pump-meets-a-pipe.md
source_hash: e82bf883
translator: agent:vi-2026-12
reviewed_by: ""
---

Người ta mua một cái bơm, trên biển của nó ghi "10 m³/h". Lắp vào rồi thì chỉ có 7 m³/h chảy ra. Bơm hỏng chăng? Không. Cái ống cũng có tiếng nói của nó.

## Bên trong một cái bơm {#sec:pum-inside}

::: figure fig:pum-inside-a-pump {fig=t2-06-inside-a-pump width=1}
Một bơm li tâm, cắt đôi. Nước vào ở giữa bánh xe và bị văng ra ngoài. Trong rãnh rộng dần quanh bánh xe, nước chậm lại, và tốc độ của nó biến thành áp suất.
:::

Loại bơm thông dụng nhất là một bánh xe quay trong một cái vỏ (@fig:pum-inside-a-pump). Nước vào ở giữa bánh xe. Các cánh kéo nước quay theo và hất ra ngoài, nên nước rời bánh xe rất nhanh. Quanh bánh xe có một rãnh càng lúc càng rộng. Ở đó nước chậm lại, và tiền trong ví tốc độ được dốc sang ví áp suất [@wikipediacentrifugal2026].

Điều này giải thích cùng lúc hai việc. Thứ nhất, bánh xe cho *tốc độ*. Động năng mà một kilôgam nhận được hầu như không tuỳ vào đó là chất lỏng nào, nên một cái bơm như thế cho nước, và cho một loại dầu dễ chảy như nước, cùng một *cột áp tính bằng mét*. Tính bằng bar thì chất lỏng nặng hơn được nhiều hơn. Thứ hai, bơm không ép một lưu lượng cố định đi qua mình. Khi nhiều nước chạy qua bánh xe, mỗi kilôgam có ít thời gian hơn và bị đẩy ít hơn. Cột áp giảm.

::: definition def:pum-pump-curve (Đường đặc tính bơm) {lean="none: tên của một đường cong đo được"}
**Đường đặc tính bơm** là cột áp $H_\mathrm{p}$ của một cái bơm theo lưu lượng $\dot V$ đi qua nó, ở một tốc độ quay của bánh xe. Đường này do đo mà có, và nhà sản xuất đưa nó kèm theo bơm.
:::

::: figure fig:pum-pump-curve-measured {fig=t2-06-pump-curve-measured width=1}
Một cái bơm, đo trong một phòng thí nghiệm ở Surat, Ấn Độ [@baloni2025]. Cột áp, hiệu suất và công suất theo lưu lượng, mỗi đại lượng chia cho giá trị của nó ở điểm tốt nhất. Chúng tôi đọc các điểm từ hình in, nên mỗi điểm có thể sai vài phần trăm.
:::

@fig:pum-pump-curve-measured là một đường như thế. Khi van đóng, bơm cho cột áp lớn nhất, gấp 1,3 lần cột áp ở điểm tốt nhất. Rồi đường cong đi xuống, lúc đầu chậm, sau đó nhanh. Hiệu suất là phần công suất trở thành áp suất của nước. Nó lên đến 66 % rồi lại giảm. Một cái bơm chạy xa điểm tốt nhất của nó là một cái lò sưởi có bánh xe. Ngay cả khi lưu lượng chỉ còn một phần mười, cái bơm này vẫn ăn một nửa công suất.

## Hai đường cong, một điểm {#sec:pum-duty}

Cái ống cũng có đường cong của nó. Nước phải lên độ cao $z$, kể cả khi hầu như không chảy. Ma sát cộng thêm vào, và khi chảy rối nó gần như tỉ lệ với bình phương lưu lượng. Vậy cái ống *đòi* cột áp
$$ H = z + C\,\dot V^2 . $$ {#eq:pum-system}
Con số $C$ gom cả chiều dài, bề ngang, độ nhám, khuỷu và van. Khép van lại một chút thì $C$ lớn lên.

Bơm *cấp* một cột áp giảm theo lưu lượng. Ống đòi một cột áp tăng theo lưu lượng. Khi dòng chảy đều, hai bên phải bằng nhau, nên chỉ có điểm cắt của hai đường cong là đứng được lâu dài (@fig:pum-two-curves-agree).

::: figure fig:pum-two-curves-agree {fig=t2-06-two-curves-agree width=1 interactive=pum-two-curves-agree}
Đường đi xuống là bơm, đường đi lên là ống. Chúng đồng ý với nhau ở một điểm. Các con số là số tròn của chúng tôi. Trên màn hình, bạn chỉnh độ cao của bể và cái van, và điểm ấy đi theo.
:::

Nếu có lúc lưu lượng hơi lớn quá thì sao? Khi ấy ống đòi nhiều hơn mức bơm cấp. Nước chậm lại cho đến khi hai bên lại đồng ý. Nếu lưu lượng nhỏ quá, bơm cấp nhiều hơn mức ống đòi, và nước nhanh lên. Vậy điểm ấy tự giữ lấy mình, như hòn bi trong lòng bát.

::: example ex:pum-duty (Lưu lượng nào sẽ chảy ra?)
Một cái bơm cho $H_\mathrm{p} = 32 - 0{,}08\,\dot V^2$, tính bằng mét khi $\dot V$ tính bằng m³/h. Bể ở cao hơn 12 m, và ống đòi $H = 12 + 0{,}12\,\dot V^2$.

*Hai bên đồng ý* khi $32 - 0{,}08\,\dot V^2 = 12 + 0{,}12\,\dot V^2$, nên $\dot V^2 = 20/0{,}20 = 100$. Lưu lượng là 10 m³/h, và cột áp là 24 m. Một nửa nâng nước lên, nửa kia là ma sát.

*Công suất.* Nước nhận $\rho gH\dot V = 998\times9{,}81\times24\times10/3600 = 650$ W. Nếu hiệu suất là 65 %, trục quay cần 1000 W.

*Nhìn lại.* Bơm và ống cùng nhau định ra lưu lượng này. Tấm biển "10 m³/h" trên bơm chỉ đúng cho riêng cái ống này.
:::

::: figure fig:pum-check-new-point {fig=t2-06-check-new-point width=1}
Dùng cho câu hỏi thứ hai bên dưới. Bể ở trên đầy dần, và mặt nước của nó dâng từ 12 lên 16 m. Điểm mới nằm ở đâu?
:::

::: check chk:a-pump-meets-a-pipe-one
1. Cái ống trong @ex:pum-duty già đi và nhám hơn. Lưu lượng tăng hay giảm? Cột áp của bơm thay đổi thế nào?
2. Trong @fig:pum-check-new-point, nước trong bể dâng thêm 4 m. Hãy chọn A, B hoặc C, và nói vì sao.
3. Bơm chạy khi van đóng. Lưu lượng và công suất có ích là bao nhiêu? Năng lượng của động cơ đi đâu?
:::

## Xin bớt nước {#sec:pum-valve-or-slower}

Bây giờ ngôi nhà chỉ cần 6,3 m³/h. Có hai cách. Cách thứ nhất là vặn van cho đến khi lưu lượng vừa đúng. Cách thứ hai là cho bánh xe quay chậm lại.

Van thì nhanh và rẻ. Nó làm đường cong của ống dốc hơn. Ở 6,3 m³/h, bơm cấp 28,8 m, nhiều hơn lúc trước. Ống không có van thì chỉ đòi 16,8 m. Khoảng chênh 12 m bị vứt đi trong van. Đó là 42 % những gì bơm đã cho.

Bánh xe quay chậm hơn thì sao? Nếu tốc độ quay chỉ còn $n$ lần tốc độ cũ thì mọi tốc độ bên trong cũng chỉ còn $n$ lần. Vậy lưu lượng ở cùng góc của cánh tỉ lệ với $n$, cột áp tỉ lệ với bình phương của tốc độ, tức là $n^2$, còn công suất, bằng lưu lượng nhân cột áp, tỉ lệ với $n^3$. Đó là các *định luật đồng dạng* của bơm [@wikipediaaffinity2026]. Chúng là một mô hình coi hiệu suất không đổi, và khi thay đổi vừa phải thì điều này gần đúng. Ở Surat, hiệu suất tốt nhất là 66 % khi quay hết tốc độ và 64 % khi quay một nửa tốc độ [@baloni2025].

::: figure fig:pum-valve-or-slower {fig=t2-06-valve-or-slower width=1}
Cùng 6,3 m³/h theo hai cách. Bên trái, người ta vặn van, và phần gạch chéo là công suất mà van vứt đi. Bên phải, bánh xe quay với 79 % tốc độ, và không có gì bị vứt đi.
:::

::: example ex:pum-slower (Cùng lưu lượng, tốn ít hơn)
Ở tốc độ $n$, cái bơm của @ex:pum-duty cho $H_\mathrm{p} = 32\,n^2 - 0{,}08\,\dot V^2$. (Đặt $\dot V/n$ vào đường cong cũ rồi nhân cột áp với $n^2$.) Ở 6,3 m³/h, ống đòi 16,8 m.

Vậy $32\,n^2 = 16{,}8 + 3{,}2 = 20{,}0$, và $n = 0{,}79$.

Công suất của nước là $\rho gH\dot V$. Dùng van thì là $998\times9{,}81\times28{,}8\times6{,}3/3600 = 490$ W. Dùng bánh xe chậm hơn thì là 290 W, tức là 0,58 lần. Với cùng hiệu suất, động cơ cũng chỉ cần 0,58 lần công suất.

*Nhìn lại.* So với lúc đầu, lưu lượng chỉ kém 37 %, vậy mà bánh xe chậm hơn cho 290 W thay vì 650 W. Van là một cái phanh. Không ai lái xe bằng cách đạp hết ga rồi chỉnh tốc độ bằng phanh.
:::

## Hai cái bơm {#sec:pum-two-pumps}

Nếu một bơm không đủ, hãy lấy hai. Chúng có mang về gấp đôi nước không?

::: figure fig:pum-two-pumps {fig=t2-06-two-pumps width=1}
Hai bơm giống nhau với cái ống của ví dụ. Mắc nối tiếp thì cột áp cộng lại. Mắc song song thì lưu lượng cộng lại. Cả hai lần, cái ống nói lời cuối cùng, và lưu lượng còn xa mới gấp đôi.
:::

Hai bơm mắc nối tiếp cho cột áp gấp đôi ở mỗi lưu lượng. Ở đây là $64 - 0{,}16\,\dot V^2$, và điểm gặp dời đến 13,6 m³/h. Hai bơm mắc song song cho lưu lượng gấp đôi ở mỗi cột áp. Khi ấy điểm gặp ở 12,0 m³/h (@fig:pum-two-pumps). Cả hai đều không gần 20. Trong ống này ma sát chiếm phần lớn, mà ma sát tỉ lệ với bình phương lưu lượng. Vậy khi ống đòi cột áp lớn thì mắc nối tiếp tốt hơn. Khi nó đòi ít, như một cái ống ngắn và rộng, thì mắc song song tốt hơn. *Hãy vẽ hai đường cong trước, rồi mới mua.*

::: check chk:a-pump-meets-a-pipe-two
1. Bơm quay với một nửa tốc độ. Ở cùng góc của cánh, cột áp và công suất của nó còn mấy phần?
2. Một ống dài nằm ngang chỉ có ma sát, nên nó đòi $H = C\,\dot V^2$. Bánh xe phải chậm lại bao nhiêu lần để lưu lượng còn một nửa, và công suất còn lại mấy phần?
3. Một ống ngắn và rộng đi lên 12 m và hầu như không có ma sát. Bạn có hai cái bơm như trong ví dụ. Có bao nhiêu nước chảy khi dùng một bơm, khi dùng hai bơm song song, và khi dùng hai bơm nối tiếp?
:::
