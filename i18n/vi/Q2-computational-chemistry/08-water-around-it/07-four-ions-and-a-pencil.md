---
title: Bốn ion và một cây bút chì
source: content/Q2-computational-chemistry/08-water-around-it/07-four-ions-and-a-pencil.md
source_hash: "cc9900d2"
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một hoạt động trên giấy.** Nó mất khoảng 40 phút, cho một người hoặc hai người. Chưa có người nào làm thử giúp chúng tôi.

## Câu hỏi

Ở @sec:sur-radius, quả cầu Born cho kết quả tốt với các ion âm và tệ với các ion dương, và lí do có vẻ nằm ở bán kính. Đó có phải là một quy tắc *dùng* được không? Bạn lập một quy tắc từ năm ion, rồi thử nó trên bốn ion khác không dự phần gì vào việc lập ra nó.

::: lab lab:sur-ball-with-a-calculator (Một quy tắc cho bán kính, và phép thử nó) {kind=activity materials=none}

Bạn cần một cây bút chì, giấy kẻ ô vuông và một máy tính bỏ túi. Bạn chỉ cầm đến các con số.

Với một quả cầu mang một điện tích trong $\ce{H2O}$, @eq:sur-born thành một dòng ngắn:
$$ \Delta G = -\frac{68\,580}{r}\ \text{kJ/mol}, \qquad r\ \text{tính bằng pm}. $$

**Bạn đoán.** Quy tắc của bạn sẽ đưa bốn ion mới vào trong vòng 5, 20 hay 50 kJ/mol so với các giá trị đã công bố? Hãy viết ra.

**Lập quy tắc.**

1. Lấy năm ion ở @sec:sur-radius. Với mỗi ion, lấy cột cuối của bảng in ra trừ đi bán kính trong tinh thể. Bạn được phần *thêm* mà quả cầu cần.
2. *Vẽ* năm phần thêm ấy theo bán kính trong tinh thể. Dùng một dấu cho ion dương và một dấu khác cho ion âm.
3. Viết bằng lời một quy tắc cho mỗi loại. Nó có thể là một con số, hoặc một vạch đi lên.

**Dùng nó.** Tờ giấy ở @fig:sur-lab-sheet có bốn ion mới cùng bán kính của chúng trong tinh thể.

4. Với mỗi ion mới, tính phần lợi với chính bán kính trong tinh thể.
5. Tính lại bằng quy tắc của bạn.
6. *Gấp tờ giấy lại* để các con số của bước 4 và bước 5 giữ nguyên. Bây giờ hãy sang phần so sánh ở dưới.

**Suy nghĩ.**

7. Tính độ lớn trung bình của bốn sai số, một lần không có quy tắc của bạn và một lần có.
8. Quy tắc của bạn được lập từ các ion nằm giữa 76 và 181 pm. Trong bốn ion mới, những ion nào nằm ngoài khoảng ấy? Bạn có tin quy tắc với một ion lớn hơn nhiều không?
9. Bạn sẽ làm gì với một ion mang hai điện tích?

:::

::: figure fig:sur-lab-sheet {fig=q2-08-lab-ball-with-a-calculator width=1}
Tờ giấy. Các bán kính là của ion có sáu hàng xóm trong tinh thể [@shannon1976; @shannonpymatgen2023]. Hai cột trống là của bạn.
:::

## So sánh

Hãy làm phần của mình trước. Đây là các con số của chúng tôi, tính bằng kJ/mol.

| Ion | Bán kính trong tinh thể | Quy tắc A | Quy tắc B | Đã công bố, hai bộ |
| --- | ---: | ---: | ---: | ---: |
| $\ce{Rb+}$, 152 pm | −451 | −293 | −272 | −276 và −275 |
| $\ce{Cs+}$, 167 pm | −411 | −275 | −251 | −253 và −250 |
| $\ce{Br-}$, 196 pm | −350 | −333 | −333 | −346 và −315 |
| $\ce{I-}$, 220 pm | −312 | −298 | −298 | −311 và −275 |

*Quy tắc A* lấy một con số cho mỗi loại: thêm 82 pm cho ion dương, và thêm 10 pm cho ion âm. *Quy tắc B* thấy phần thêm của các ion dương tăng dần, 68, 84 và 93 pm, và kẻ một nét thẳng qua ba điểm này. Nó cho 100 pm với rubidium và 106 pm với caesium, còn 10 pm của các ion âm thì giữ nguyên. Các giá trị đã công bố lấy từ đúng hai bộ số liệu như trước [@joung2008].

*Các sai số*, so với trung bình của hai bộ: trung bình 93 kJ/mol với bán kính trong tinh thể, 12 với Quy tắc A, và 3 với Quy tắc B. Vậy một quy tắc có hai con số lấy đi phần lớn sai số, mà bốn ion này không dự phần gì vào việc lập ra nó. Với các ion âm, hai bộ số liệu cách nhau 31 và 36. Cả hai quy tắc đều rơi vào khoảng giữa chúng, và không ai đòi hơn được.

*Khoảng dùng được.* Bromide và iodide lớn hơn cả năm ion của quy tắc. Rubidium và caesium nằm giữa 76 và 181 pm, nhưng chúng lớn hơn potassium, ion *dương* lớn nhất trong năm ion. Nếu quy tắc của bạn xử lí hai loại riêng ra, cả bốn ion mới đều nằm ngoài khoảng của nó.

*Quy tắc B có phải là vật lí tốt không?* Hãy cẩn thận. Nó có một nét thẳng qua ba điểm và đi quá điểm cuối cùng. Ở đây nó đúng. Lí do phía sau con số 82 pm là có thật: nguyên tử oxygen của dung môi không thể đến gần hơn kích thước của chính nó. Còn việc phần thêm phải tăng theo ion thì không suy ra được từ điều gì trong chương này.

*Hai điện tích.* Công thức nói phần lợi gấp bốn. Nhưng một điện tích đôi kéo lớp đầu tiên vào mạnh hơn, nên phần thêm sẽ nhỏ hơn. Không ion nào của bạn nói được là nhỏ hơn bao nhiêu. Quy tắc lập từ các ion mang một điện tích là quy tắc cho các ion mang một điện tích.

Bạn vừa làm bằng tay điều mà những người làm ra một mô hình dung môi làm bằng máy tính. Họ chỉnh một số ít bán kính cho đến khi nhiều giá trị đo ra đúng. Và họ cũng phải hỏi câu hỏi ở bước 8 của bạn.
