---
title: Cắt một tấm bản đồ
source: content/Q2-computational-chemistry/11-charges-orbitals-and-stories/06-cut-a-map.md
source_hash: "cbd842d9"
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Chúng tôi đã tính mọi phép cộng bằng một chương trình. Chưa có ai làm bài thực hành này bằng bút chì cho cuốn sách.

## Câu hỏi

Một buổi chiều, trời mưa trên ba thị trấn. Có người đo lượng mưa ở mỗi ô của tấm bản đồ. Bao nhiêu trong số đó rơi xuống thị trấn Ahm? Hãy viết ra thị trấn nào trong ba thị trấn được nhiều nhất. Hãy ước lượng bằng mắt, trước khi đếm.

::: lab lab:chg-cut-a-map (Một tấm bản đồ, ba cách cắt) {kind=activity materials=none}

Bạn cần một cây bút chì, ba màu nhạt và @fig:chg-lab-map. Hãy dành 25 phút. Nếu có ba người, mỗi người làm một cách cắt, và cuối cùng các bạn so với nhau.

**Tấm bản đồ.** Nó có 30 ô. Con số trong một ô là lượng mưa đã rơi xuống đó, tính bằng milimet. Các thị trấn là Ahm (A), Bel (B) và Cor (C). Một con sông chảy từ trên xuống dưới, với một cây cầu. Các nét đứt là ranh giới của ba quận.

1. *Thị trấn gần nhất.* Giao mỗi ô cho thị trấn gần nhất, đo thẳng bằng thước từ giữa ô. Tô màu các ô và cộng lượng mưa của mỗi thị trấn.
2. *Ranh giới.* Bây giờ mỗi ô thuộc về thị trấn của quận mà nó nằm trong. Hãy cộng lại lần nữa.
3. *Đi bộ.* Một ô thuộc về thị trấn mà một người nông dân đi đến được trước nhất. Người ấy đi từ ô này sang ô kia qua một cạnh, không qua một góc, và chỉ qua sông ở cây cầu. Hãy đếm số bước.
4. Điền vào bảng. Cộng mỗi hàng lại.

| Cách cắt | Ahm | Bel | Cor | cả ba |
| --- | --- | --- | --- | --- |
| thị trấn gần nhất | | | | |
| ranh giới | | | | |
| đi bộ | | | | |

**Cũng như vậy với hai electron.** Hãy lấy liên kết của @ex:chg-two-functions. Nguyên tử 1 có 0,320 của riêng nó, nguyên tử 2 có 1,125, và 0,600 nằm trong phần xen phủ. Cuối cùng mọi thứ được chia cho 1,0225.

5. Chia đôi phần xen phủ. Đây là quy tắc thứ nhất của chương.
6. Chia nó theo tỉ lệ của những gì hai bên đã có.
7. Trao hết nó cho nguyên tử có nhiều hơn.

:::

::: figure fig:chg-lab-map {fig=q2-11-lab-cut-a-cake width=1}
Bản đồ lượng mưa. Các con số tính bằng milimet, lượng mưa và các thị trấn là do chúng tôi nghĩ ra.
:::

## Bạn sẽ thấy gì {#sec:chg-lab-found}

Hãy tự đếm trước đã. Đây là kết quả của chúng tôi:

| Cách cắt | Ahm | Bel | Cor | cả ba |
| --- | ---: | ---: | ---: | ---: |
| thị trấn gần nhất | 58 | 33 | 32 | 123 |
| ranh giới | 75 | 21 | 27 | 123 |
| đi bộ | 37 | 47 | 39 | 123 |

Lượng mưa là như nhau ở cả ba hàng, và tổng cũng vậy. Nhưng Ahm có 75 theo một quy tắc và 37 theo một quy tắc khác. Nó có nhiều mưa nhất theo hai quy tắc và ít nhất theo quy tắc thứ ba. Có phải ở Ahm mưa nhiều hơn ở Bel không? Tấm bản đồ không trả lời được câu này, vì chữ "ở" còn chưa xong.

*Hai electron.* Theo lối chia đôi, nguyên tử 1 có 0,61 electron, theo tỉ lệ của các phần riêng thì có 0,44, và nếu kẻ thắng lấy hết thì có 0,31. Lần nào tổng cũng là 2,00.

Hãy nhìn những ô đổi chủ. Những ô nặng nằm bên bờ sông, có nhiều mưa và không có thị trấn nào. Một liên kết là một chỗ như thế: mật độ cao, và không có hạt nhân. Những ô có chính các thị trấn thì không bao giờ đổi. Cũng vậy, các electron ở sát một hạt nhân không gây tranh cãi nào giữa các quy tắc, còn các electron của liên kết gây ra gần như toàn bộ cuộc tranh cãi.

## Thay đổi một điều

- Bỏ cây cầu đi, và đếm lại theo lối đi bộ. Các tổng có thay đổi không? Hãy tìm lí do trước khi đếm.
- Lượng mưa trung bình *cho mỗi ô* là một con số khác. Hãy tính nó cho Ahm theo ba cách cắt. Nó dời đi ít hơn tổng. Vì sao?
- Hãy nghĩ ra một quy tắc thứ tư mà ông thị trưởng của Cor sẽ thích. Nó có tệ hơn các quy tắc kia không? Bạn sẽ lập luận thế nào?
