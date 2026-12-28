---
title: Bốn loại khuyết tật
source: content/M2-solid-state-chemistry/09-empty-places/01-four-kinds-of-fault.md
source_hash: a4557f82
translator: agent:vi-2026-12
reviewed_by: ""
---

Tinh thể là một hình mẫu lặp lại (@def:brg-crystal). Vậy định nghĩa khuyết tật thì dễ: đó là một chỗ mà hình mẫu không được giữ đúng. Nhưng hình mẫu có thể hỏng ít hay hỏng nhiều. Có khi thiếu một ion. Có khi cả một lớp kết thúc giữa lòng tinh thể. Có khi hai mảnh quay về hai hướng khác nhau gặp nhau. Ở đây chúng ta bắt đầu với những khuyết tật nhỏ nhất, còn @sec:vac-lines trở lại với những khuyết tật lớn.

::: definition def:vac-point-defect (Khuyết tật điểm) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Khuyết tật điểm** là một khuyết tật chỉ dính đến một chỗ của tinh thể, hay vài chỗ nằm cạnh nhau. Cách đó vài bước, hình mẫu lại tiếp tục như chưa hề có chuyện gì.
:::

## Ở một chỗ thì cái gì có thể sai {#sec:vac-four-kinds}

Hãy nghĩ đến một nhà hát có ghế đánh số và một danh sách khách. Ở một cái ghế, có bốn chuyện sai có thể xảy ra. Ghế trống. Có người ngồi ở bậc thềm giữa các ghế. Một người lạ ngồi vào đó. Hoặc hai người khách đã đổi chỗ cho nhau. Trong tinh thể cũng vậy (@fig:vac-four-kinds).

::: figure fig:vac-four-kinds {fig=m2-09-four-kinds width=1}
Bốn loại khuyết tật điểm, mỗi loại trong một lớp. Ở lớp thứ hai, khuyết tật này đi kèm một khuyết tật khác: ion xen giữa các chỗ đã để chỗ của chính nó trống.
:::

::: definition def:vac-vacancy (Nút khuyết) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Nút khuyết** là một chỗ của hình mẫu mà ở đó thiếu nguyên tử hay thiếu ion.
:::

*Chỗ trống* là khuyết tật đơn giản nhất, và trong muối nó là khuyết tật quan trọng nhất. "Chỗ trống" và "nút khuyết" là một. Chúng tôi không nói "hốc". Trong tập này, hốc là khoảng không giữa những quả bóng xếp khít, và nó thuộc về tinh thể hoàn hảo. Nút khuyết thì không.

*Ion xen giữa các chỗ* nằm ở nơi mà hình mẫu không hề có chỗ nào. Nó cần khoảng không, nên thường là một ion nhỏ.

*Ion lạ* là một nguyên tố khác nằm ở một chỗ của hình mẫu: potassium trong muối, bromide trong muối. Màu đỏ của ruby đến từ những khuyết tật như thế, cụ thể là từ chromium (crom) trong một tinh thể aluminium oxide (nhôm oxit) (@sec:bor-skin). Ion lạ gọi là tạp chất khi không ai muốn có nó, và là chất pha tạp khi có người muốn. Tinh thể không biết sự khác nhau ấy.

*Đổi chỗ* xảy ra khi hai loại nguyên tử rất giống nhau, như trong một số tinh thể gồm hai kim loại. Trong muối gần như không có khuyết tật này. Một ion chloride ở chỗ của sodium sẽ có sáu ion chloride khác vây quanh, và nó bị đẩy từ mọi phía.

Hình ảnh nhà hát có một điểm yếu. Khách ngồi đâu cũng vẫn là khách. Còn ion thì có *điện tích*, và khi nó đi khỏi, điện tích của chỗ ấy cũng đổi. Mục 9.2 nói về chuyện này.

## Hiếm, mà vẫn ở ngay gần {#sec:vac-rare}

Bao nhiêu chỗ trống thì gọi là "nhiều"? Hãy lấy một nút khuyết cho mỗi triệu chỗ của sodium. Không cái cân nào cho thấy nó, và không giản đồ tia X nào cho thấy nó. Nghe như bạn phải đi xa lắm mới gặp được một nút.

Vậy xa bao nhiêu? Hãy chia cho mỗi nút khuyết một khối lập phương tinh thể của riêng nó. Một ô mạng có cạnh $a$ có bốn chỗ của sodium, nên tỉ lệ chỗ trống $x_\mathrm{v}$ nghĩa là $4x_\mathrm{v}/a^3$ nút khuyết trong mỗi đơn vị thể tích. Khối lập phương thuộc về một nút có cạnh
$$ d = \frac{a}{\sqrt[3]{4x_\mathrm{v}}} . $$ {#eq:vac-distance}

::: figure fig:vac-one-in-a-million {fig=m2-09-one-in-a-million-seen width=1}
Từ một chỗ trống của sodium đến chỗ trống kế tiếp. Mỗi chấm là một bước từ sodium sang sodium, 399 pm.
:::

Với $x_\mathrm{v} = 10^{-6}$ và $a = \qty{564}{pm}$, ta được $\qty{35500}{pm}$, tức 89 bước từ sodium sang sodium (@fig:vac-one-in-a-million). Một triệu chỗ, mà chỉ 89 bước! Lí do là căn bậc ba. Tinh thể có ba chiều, và một khối lập phương có 100 chỗ dọc theo mỗi cạnh thì bên trong có một triệu chỗ. Nút khuyết kế tiếp ở ngay góc phố.

## Không phải khuyết tật nào cũng là mất mát {#sec:vac-not-a-loss}

Từ "khuyết tật" nghe như một cái cốc vỡ. Hãy bỏ cảm giác ấy đi. Hình mẫu cho chất rắn khối lượng riêng và hình dạng của nó. Các khuyết tật cho nó nhiều thứ mà nhờ đó chúng ta dùng nó. Chỗ trống và ion xen giữa để cho điện tích đi qua một chất rắn, nên mới có được một loại pin mà bên trong là chất rắn (Chương 11). Một nguyên tử lạ trong một triệu nguyên tử quyết định silicon dẫn điện tốt đến đâu (Chương 8). Và màu sắc cũng đến từ các khuyết tật.

::: figure fig:vac-check-find {fig=m2-09-check-find-four width=0.75}
Một lớp có bốn khuyết tật.
:::

::: check chk:vac-find-four
1. Hãy tìm bốn khuyết tật trong @fig:vac-check-find, và nói mỗi khuyết tật thuộc loại nào.
2. Có người tìm ra *năm* khuyết tật, vì ion xen giữa hẳn phải để lại một chỗ trống. Bạn trả lời thế nào?
3. Cứ một nghìn chỗ thì một chỗ trống. Từ nút khuyết này đến nút khuyết kế tiếp là bao nhiêu bước từ sodium sang sodium?
:::
