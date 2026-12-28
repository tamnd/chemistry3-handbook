---
title: Dập tắt ánh sáng
source: content/P9-photochemistry/06-putting-out-the-light/index.md
source_hash: 451bbaac
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:qch-opening {fig=p9-06-opening-a-pinch-of-salt width=1}
Hai cốc có cùng một lượng quinine trong cùng một thứ ánh sáng không nhìn thấy. Cốc bên phải còn có một nhúm muối ăn, khoảng 0,6 gam trong mỗi lít. Nó chỉ sáng bằng một nửa. Hình vẽ minh hoạ.
:::

Năm 1852, George Stokes có một dung dịch phát sáng màu xanh lam trong thứ ánh sáng mà không ai nhìn thấy. Chất ấy là quinine. Ông thêm muối ăn, và màu xanh biến mất [@stokes1852].

Ta hãy làm lại điều này trên giấy, với ít muối hơn. Hai cốc đứng trong một phòng thí nghiệm tối. Cả hai chứa cùng một lượng quinine trong acid loãng. Cả hai đứng trong cùng một ánh sáng tử ngoại. (Những ngọn đèn như thế làm hại mắt và da, và chúng thuộc về một phòng thí nghiệm có người được đào tạo.) Một cốc sáng xanh rực. Cốc kia chỉ sáng bằng một nửa. Chỗ khác nhau duy nhất là một nhúm muối ăn.

Muối đã phá huỷ một nửa số quinine chăng? Không. Stokes lấy lại được quinine của mình, và nó lại phát sáng. Muối đã nuốt ánh sáng của đèn chăng? Muối không có màu, và dung dịch vẫn trong như trước. Muối có bị dùng hết khi làm việc này không? Không có gì cho thấy như vậy, và ở mục đầu tiên bạn sẽ gặp một phép thử cho điều này.

*Không phân tử quinine nào bị mất, muối vẫn là muối, vậy mà một nửa ánh sáng đã biến đi. Ai đã lấy nó?*

Bạn sẽ bắt kẻ trộm bằng một đường thẳng. Một phép đo thứ hai, với một cái đồng hồ, sẽ cho bạn biết kẻ trộm tình cờ đi ngang qua, hay đã ngồi sẵn ở đó trước khi đèn bật. Và cuối cùng bạn sẽ thấy rằng một kẻ trộm cũng có thể có ích. Một sợi thuỷ tinh mảnh có thể cho biết quanh đầu sợi có bao nhiêu oxygen, vì oxygen lấy trộm ánh sáng của nó.

## Mục tiêu

Sau chương này bạn có thể:

- nói một đối tác làm gì với một phân tử kích thích, và tính phần phát sáng còn lại;
- suy ra định luật Stern-Volmer trong một dòng, vẽ nó từ dữ liệu, và đọc độ dốc của nó kèm độ không đảm bảo;
- đi từ độ dốc và một thời gian sống đến tốc độ của vụ trộm, rồi so nó với giới hạn tốc độ của chất lỏng;
- nói vì sao chỉ riêng độ sáng thì không phân biệt được một va chạm với một cặp, và phép đo nào phân biệt được;
- giải thích một dải ánh sáng thứ hai lớn dần khi dung dịch đậm hơn;
- đổi thời gian sống của một sợi phát sáng thành một áp suất oxygen.

## Bạn đã sẵn sàng chưa?

Bạn cần có: phần và thời gian sống của một phân tử kích thích (@der:jab-shares, @def:jab-lifetime), tốc độ gặp nhau trong chất lỏng (@def:cro-diffusion-limit), một đường thẳng tốt nhất với độ không đảm bảo của nó (@def:fit-best-line, @sec:fit-constant-error), và [[equilibrium-constant|hằng số cân bằng]].

1. Một trạng thái có hai lối ra, với $k = 3 \times 10^{7}$ và $2 \times 10^{7}\ \mathrm{s^{-1}}$. Phần nào đi theo lối thứ nhất, và thời gian sống là bao nhiêu?
2. Hai phân tử nhỏ gặp nhau trong nước ở 25 °C thường xuyên hết mức mà sự khuếch tán cho phép. Hằng số tốc độ lớn khoảng bao nhiêu?
3. Với A + B ⇌ AB, hằng số cân bằng là 50 L/mol. B có mặt với 0,020 mol/L, nhiều hơn A rất nhiều. Bao nhiêu phần của A nằm trong các cặp?

Các câu trả lời là: 0,60 và 20 ns. Khoảng 7 × 10⁹ L/(mol s). Tỉ số giữa số cặp và số A tự do là 50 × 0,020 = 1, vậy là một nửa.

## Dự đoán

Muối làm sự phát sáng của một dung dịch giảm còn một nửa. Một nhà hoá học còn đo cả *thời gian sống* của sự phát sáng, trong cốc không có muối và trong cốc có muối. Thời gian sống sẽ thế nào: giảm còn một nửa, giữ nguyên, hay là bạn không thể biết điều đó từ độ sáng?

Hãy viết ra câu trả lời của bạn và một câu nói vì sao. Bạn sẽ cần đến nó ở mục thứ tư.
