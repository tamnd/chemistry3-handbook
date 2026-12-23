---
title: Nghe thì có vẻ đúng
source: content/P3-chemical-thermodynamics/04-the-one-way-street/08-it-sounds-right.md
source_hash: 6b4b0eb2
translator: agent:vi-2026-12
reviewed_by: ""
---

Ba câu nghe có vẻ đúng sau khi học xong bài đầu tiên về nhiệt. Hãy đọc từng câu và tự quyết định trước khi đọc tiếp.

## Bên này mất, bên kia được

::: misconception mis:one-entropy-kept (Entropy của thế giới không thay đổi)
*"Cà phê mất 194,6 J/K, vậy căn phòng được 194,6 J/K."*

Năng lượng cư xử như thế, khối lượng và điện tích cũng vậy. Trong một khoá vật lí ở Hoa Kỳ, gần hai phần ba số sinh viên suy luận về entropy theo cách này, và các bài học không thay đổi được bao nhiêu [@christensen2009]. Nhưng căn phòng được 213,9 J/K. Nhiệt ở hai bên như nhau còn nhiệt độ thì không, nên $q/T$ không thể như nhau. Năng lượng không sinh ra và cũng không mất đi. Entropy thì có thể sinh ra, nhưng không thể mất đi (@sec:one-coffee). @fig:one-misconception-entropy-kept cho thấy cả hai trên một tách.
:::

::: figure fig:one-misconception-entropy-kept {fig=p3-04-misconception-entropy-kept width=1}
Một tách cà phê nguội đi. Hai thanh của năng lượng triệt tiêu nhau. Hai thanh của entropy thì không.
:::

Đây là một phép thử cho những câu của chính bạn: chỗ nào có chữ "entropy", hãy thay bằng "năng lượng". Nếu câu ấy bỗng nghe quen tai, hãy xem lại nó.

## Dưới 100 phần trăm, vậy là chạy được

::: misconception mis:one-below-hundred (Động cơ nào dưới 100 % cũng có thể có)
*"Động cơ này làm ra 40 J công từ 50 J nhiệt. Như thế là 80 %, chưa đến 100 %, vậy nó chạy được."*

Trong một nghiên cứu, khoảng 15 % số sinh viên nói như vậy về một động cơ kiểu này, và thêm 25 % nữa chỉ nhìn vào tổng số jun [@cochran2006]. Cả hai nhóm đều đã học xong. Giới hạn không phải là 100 %. Nó là $1 - T_\mathrm{c}/T_\mathrm{h}$, và muốn được 80 % với một con sông 20 °C thì nguồn nóng cần ít nhất 1466 K. Trước khi tin một động cơ, hãy hỏi hai nhiệt độ của nó (@sec:one-carnot).
:::

Nhầm lẫn này có một người chị em: *một động cơ hoàn hảo sẽ biến mọi nhiệt thành công, còn động cơ có thật thì không làm được vì ma sát.* Một động cơ không có chút ma sát nào cũng cho nhiệt sang nguồn lạnh. Nó buộc phải thế. Khí của nó chỉ trở về chỗ xuất phát khi đã bỏ lại phần entropy lấy từ nguồn nóng, và phần entropy ấy chỉ có thể ra đi cùng với nhiệt.

## Entropy là sự lộn xộn

Một cái bàn học giữ entropy của nó ở đâu? @fig:one-misconception-room-in-disorder chỉ ra chỗ ấy.

::: misconception mis:one-disorder (Căn phòng bừa bộn có nhiều entropy hơn)
*"Entropy là sự lộn xộn, và bàn của mình thì đầy entropy."*

Tập P2 đã tính cho một cái bàn (@sec:why-not-disorder): sự bừa bộn trên đó đáng giá chừng $10^{-21}$ J/K. Đây cũng là chuyện ấy, nhưng với một nhiệt kế. Lấy 1500 J/K cho mỗi kilôgam gỗ và giấy, tức là 30 000 J/K cho cái bàn 20 kg. Khi nó ấm lên một phần trăm kelvin, entropy của nó tăng 1 J/K. Người dọn bàn làm căn phòng ấm lên, và entropy tăng. Các bài kiểm tra và phỏng vấn với sinh viên [@bennett2007] cùng mười ví dụ của Frank Lambert [@lambert2002] cho thấy hình ảnh sự lộn xộn dẫn đến câu trả lời sai ở chỗ nào.
:::

::: figure fig:one-misconception-room-in-disorder {fig=p3-04-misconception-room-in-disorder width=1}
Entropy của một cái bàn ở đâu? Không phải ở sự bừa bộn. Nhiệt kế tìm thấy nó trong hơi ấm của gỗ và của không khí.
:::

Trong chương này, ta chưa lần nào cần đến chữ "lộn xộn". $S$ là nhiệt chia cho nhiệt độ dọc theo một đường chậm. Bạn đo được nó.
