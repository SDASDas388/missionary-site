"""EDA 知识：是什么"""

import streamlit as st


def _card(title: str, body: str) -> None:
    with st.container(border=True, height="stretch"):
        st.markdown(f"**{title}**")
        if body:
            st.markdown(body)


def render() -> None:
    name_en, name_zh = st.columns(2)
    with name_en:
        _card("ELectronic Design Automation", "")
    with name_zh:
        _card("中文名叫 “电子设计自动化”", "")

    st.info(
        "是指利用计算机辅助设计（CAD）软件，来完成超大规模集成电路（VLSI）芯片的功能设计、综合。。。。。",
        title="维基百科",
    )

    st.markdown("**换句话说：**")
    say_a, say_b, say_c = st.columns(3)
    with say_a:
        _card("芯片设计、制造全流程涉及到的软件集合", "")
    with say_b:
        _card("写文章：work,设计芯片：EDA", "")
    with say_c:
        _card("不是一个软件，是一系列软件，数百个工具", "")

    st.subheader("芯片是如何设计的？")
    st.markdown("**芯片设计流程**")
    spec, front, back = st.columns(3)
    with spec:
        _card(
            "规格定义：计算什么问题？",
            "是设计GPU还是设计CPU，设计出来要求是两个G还是3个G，设计出来的目的是打游戏呢还是做什么的，芯片的功耗是什么。",
        )
    with front:
        _card(
            "前段设计：功能是否正确？",
            "具体实现，把逻辑理清，然后将其实现出来。",
        )
    with back:
        _card(
            "后端设计：如何制造出来？",
            "我们如何把这个功能设计出来，比如说如何在硅片上面摆放出来，如何进行连接。",
        )

    st.markdown("**能不能不用EDA？**")
    early, scale, level = st.columns(3)
    with early:
        _card("能！早期。", "")
    with scale:
        _card("大规模集成电路的出现：用电脑设计电脑", "")
    with level:
        _card("EDA水平制约着设计水平", "")
    st.markdown(
        """
        上世纪七十年代，我们工程师就是没有EDA工具，就是靠手工，一个个器件摆出来，随着后期发展，规模越来越大，人已经无法完成这种量级了，所以就需要电脑进行辅助设计，因为人力是无法完成的，所以EDA的发展就是时代必须的。
        如果没有EDA设计的验证，很多公司是不敢去使用的，
        """
    )

    st.subheader("芯片是如何制造的？")
    st.markdown("**芯片制造流程**")
    steps = ["晶圆制造", "光刻", "刻蚀", "离子注入", "薄膜沉淀", "封装测试"]
    step_cols = st.columns(len(steps))
    for column, step in zip(step_cols, steps):
        with column:
            _card(step, "")
    st.markdown(
        """
        这个知识相对来说非常的复杂，这里知识详细了解还是可以问一下AI的，这里只是简单的介绍，首先是沙子提纯，把硅片做出来，2.我们用光刻机把芯片给映射到硅片上面，
        大致可以一节为，我们造房子的图纸。有了图纸之后，就需要用到刻蚀把地基打好，用离子注入，薄膜沉积等方法吧，那么图纸有了，然后地基也搭建好了，这个时候我们房子也盖好了，我们需要相应的装修。
        我们这里叫做 封装测试。注意，在国内我们大部分就将芯片制造和芯片封装分开，这是合理的。尤其是先进设计，3D，IC的出现，封装变的越来越复杂，技术难度越来越高。
        """
    )

    st.markdown("**EDA很重要**")
    cost, signoff, check, yield_card = st.columns(4)
    with cost:
        _card("制造成本过于高昂", "")
    with signoff:
        _card("签核：流片之前确保没有问题", "")
    with check:
        _card("检测：及早发现问题", "")
    with yield_card:
        _card("良率：成本！", "")
    st.markdown(
        "由此我们可以看出来，环节的复杂性就导致了制造成本的增加，而EDA的作用就是最早的时间发现问题的出现"
    )

    broad, narrow = st.columns(2)
    with broad:
        with st.container(border=True, height="stretch"):
            st.markdown("**广义**")
            st.markdown(
                """
                - 设计、制造、封装
                - 制造设备软件
                - IP
                - 检测仪器与制造仪器
                """
            )
            st.markdown(
                """
                硬件的驱动，比如说光刻机，他并不是只有一个机器，还需要附加一些软件，另外很多EDA的厂商会进行一些IP业务，IP是指提前设计好的一些简单芯片，一个典型的就是IO设备，
                输入输出，比如说连接外设的USB，连接视频的HDMI，几乎每个设计都需要这些，几乎每个设备都需要这些，但是并不是每家厂商有这个能力，或者说值得自己去设计，所以一个非常通行的方案就是买现成的，那这种就叫做为IP,
                比如说最大EDA厂商synopsis，同时他也是全球第二大的IP设计厂商。
                """
            )
    with narrow:
        with st.container(border=True, height="stretch"):
            st.markdown("**狭义**")
            st.markdown(
                """
                - 设计 EDA
                - 数字 EDA
                - 逻辑综合、系统仿真、布局布线、签核
                - 验证、SPICE……
                """
            )
            st.markdown(
                """
                设计EDA中我们又分数字和模拟，数字：只区分0，1的。模拟要一个真实的一个连续变化的一个电路。物理上面所有的芯片全部都是模拟的，数字电路是我们的一个抽象，我们
                可以设计一个更快的更复杂的电路，那在数字和模拟电路中间，数字电路是占比最大的，比如说逻辑综合可以类比为软件里面的编译器系统仿真，系统仿真可以类比为在软件里面跑的一些测试，debug.
                布局布线，签核是后端的：就是说我要把这些这么多晶体管放在什么位置，他们中间怎么连。签核就是刚才说的流片之前，生产之前我检查一下能不能满足各种需求。生产完了是不是能够满足正常工作。
                SPICE就是模拟一些EDA1
                """
            )

    st.subheader("追求极致")
    huge, precise, reliable = st.columns(3)
    with huge:
        _card("极大规模：百亿晶体管，T 级别内存", "")
    with precise:
        _card("极高精度：长度：nm 级别，时间：ps 级别", "")
    with reliable:
        _card("极高可靠性：一个不能坏", "")
    st.markdown("芯片行业本身是一个追求极致的行业，EDA为芯片所属物，")

    st.subheader("跨领域")
    field, experience, tools = st.columns(3)
    with field:
        _card("计算机、微电子、数学、化学……", "")
    with experience:
        _card("每个领域都需要长时间的经验积累", "")
    with tools:
        _card("不同工具天壤之别", "")

    eda_side, litho_side = st.columns(2)
    with eda_side:
        with st.container(border=True, height="stretch"):
            st.markdown("**EDA：芯片之母**")
            st.markdown(
                """
                - 高度垄断
                - 底子微薄
                """
            )
    with litho_side:
        with st.container(border=True, height="stretch"):
            st.markdown("**光刻机：芯片之父？**")
            st.markdown(
                """
                - 高端制造
                - 进展迅速
                """
            )
    st.markdown(
        "芯片分为一软一硬，软的是EDA开发，目前以华为为代表的一些优秀的功能当前的能力以无法被卡脖子，但是硬件这方面当前我国的技术依然处于待发展的阶段"
    )

    st.markdown(
        ''':red[missionary--2026.11.24]''',
        text_alignment="right",
    )
