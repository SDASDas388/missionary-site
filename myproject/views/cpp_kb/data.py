"""C++ 知识：数据的共享与保护"""

import streamlit as st


def _part(title: str, body: str) -> None:
    with st.container(border=True):
        st.markdown(f"**{title}**")
        st.markdown(body)


def _show_scope() -> None:
    details = {
        "函数原型作用域": (
            """
            int hour = 8;

            void setTime(int hour, int minute);

            int minute = 30; // 和原型参数 minute 不是同一个名字
            """,
            "原型括号里的 `hour`、`minute` 只在这一行声明里有效。声明结束，这两个参数名就消失，所以后面可以再声明变量 `minute`。参数名也可以省掉，写成 `void setTime(int, int);`。",
        ),
        "局部作用域": (
            """
            void demo(int step) { // step 的作用域是整个函数体
                int n = 1;
                if (step > 0) {
                    int n = 2;    // 这个 n 只在 if 的花括号里
                }
            }
            """,
            "函数定义里的形参，以及花括号里声明的变量，都属于局部作用域。内层的 `n` 从它的声明处开始，到这个块结束。`for (int i = 0; ...)` 里的 `i` 只属于这条 for 语句。",
        ),
        "类作用域": (
            """
            class Clock {
            public:
                void set(int hour) { this->hour = hour; }
            private:
                int hour;
            };
            """,
            "成员名 `hour`、`set` 处在类作用域里。类外通过对象写 `myClock.set(8)`，或通过类名写 `Clock::set`。类内的形参 `hour` 挡住了成员 `hour`，成员要用 `this->hour` 取到。",
        ),
        "文件作用域": (
            """
            int total = 0;          // 从这行起，到本文件末尾

            void add(int value) {
                total = total + value;
            }
            """,
            "写在所有函数和类外面的名字，从声明处一直到这个源文件末尾。教材把这个范围叫做文件作用域。它其实放在全局命名空间里，别的文件要用它，需要再写一条 `extern` 声明。",
        ),
        "命名空间作用域": (
            """
            namespace tool {
                int count = 0;
                void add() { ++count; }
            }

            void run() {
                tool::add();        // count 成为 1
            }
            """,
            "`namespace` 的花括号是一个命名空间作用域。里面的 `count` 和 `add` 从声明处一直到这个命名空间结束。命名空间可以在后面再次打开，新的声明接着放进同一个空间。使用时写出 `tool::add`。",
        ),
        "枚举类作用域": (
            """
            enum class Color { Red, Green, Blue };

            Color ink = Color::Red;
            """,
            "`enum class` 的枚举项放在枚举类自己的作用域里。`Red` 在外面不存在，要写成 `Color::Red`。上一章的 `enum Weekday` 没有这个边界，`MON` 会直接进入外层作用域。",
        ),
    }
    kind = st.segmented_control(
        "看哪一种作用域",
        list(details),
        default="局部作用域",
        required=True,
        wrap=True,
        key="cpp_data_scope",
    )
    code, text = details[kind]
    st.code(code, language="c++")
    st.markdown(text)


def _show_visibility() -> None:
    choice = st.segmented_control(
        "demo 里面写哪个名字",
        ["局部 n", "全局 ::n"],
        default="局部 n",
        required=True,
        key="cpp_data_visible",
    )
    seen = 2 if choice == "局部 n" else 1
    home = "函数里的局部变量" if choice == "局部 n" else "文件作用域里的全局变量"
    unqualified, qualified = st.columns(2)
    with unqualified:
        _part("`n`", "看见的是 **2**。局部变量从声明处开始把同名的全局变量挡住，不带限定的名字用的是里层这一份。")
    with qualified:
        _part("`::n`", "看见的是 **1**。前面的 `::` 从全局作用域取名字，局部变量挡不住这条写法。")
    st.metric(f"这次 `{choice}` 的值", seen)
    st.markdown(f"当前选中的 `{choice}` 来自 **{home}**。作用域说的是名字在哪里声明过；可见性说的是这个位置不加限定时，实际用到的是哪一个。")


def _show_lifetime() -> None:
    calls = st.slider("f 已经被调用了几次", 1, 4, 2, key="cpp_data_calls")
    static_card, auto_card = st.columns(2)
    with static_card:
        st.metric("静态局部 s", calls)
    with auto_card:
        st.metric("这一次的自动变量 a", 1)
    st.markdown(
        f"`s` 具有静态生存期。第一次进入 `f` 时它从 0 开始，之后一直留着，所以第 {calls} 次调用结束时它是 **{calls}**。"
        "`a` 具有动态生存期。每次进入 `f` 都重新创建，从 0 加到 1，函数返回时析构。上一次的 `a` 不会留下来。"
    )
    born = st.segmented_control(
        "看哪一种对象的生命期",
        ["全局 g", "静态局部 s", "自动变量 a", "new 出来的对象"],
        default="静态局部 s",
        required=True,
        wrap=True,
        key="cpp_data_born",
    )
    notes = {
        "全局 g": "程序开始、`main` 还没执行时，`g` 已经构造。`main` 返回、程序结束时它才析构。整个运行期间它都在。",
        "静态局部 s": "第一次执行到它的声明时构造。函数返回后它不析构，下一次进来接着用同一份。程序结束时才析构。",
        "自动变量 a": "执行到声明时构造，离开它所在的块时析构。下一次调用是另一个新对象。",
        "new 出来的对象": "`new int(7)` 在自由存储区创建对象，生命期从这条 `new` 开始。执行 `delete` 时析构并释放内存。忘了 `delete`，这块对象会一直留到进程结束。",
    }
    st.info(notes[born], title=born)


def _show_static_members() -> None:
    alive = st.slider("现在还活着的 Counter", 0, 5, 3, key="cpp_data_alive")
    st.metric("Counter::alive", alive)
    st.markdown(
        f"屏幕上可以有 {alive} 个对象，`alive` 仍然只有一份，属于类 `Counter`，不属于某一个对象。"
        "每构造一个对象，构造函数执行 `++alive`；每析构一个，析构函数执行 `--alive`。"
        "`aliveCount` 是静态成员函数，没有 `this`，里面直接写的是这份共有的 `alive`。"
    )


def _show_friend() -> None:
    rules = {
        ("普通函数", "读 radius"): (
            False,
            "`print` 不是成员，也不是友元。`c.radius` 是私有成员，编译器拒绝类外直接读取。",
        ),
        ("友元函数", "读 radius"): (
            True,
            "`readRadius` 在类里用 `friend` 声明过。它仍然不是成员函数，但可以读 `c.radius`。",
        ),
        ("友元类 Drawer", "读 radius"): (
            True,
            "`friend class Drawer` 让 `Drawer` 的成员函数都能访问 `Circle` 的私有成员。`paint` 里可以写 `c.radius`。",
        ),
        ("无关的类", "读 radius"): (
            False,
            "友元不会传递。`Drawer` 是友元，并不表示别的类也是。无关类的成员函数仍然不能读 `radius`。",
        ),
    }
    with st.container(horizontal=True, vertical_alignment="bottom", gap="medium"):
        who = st.segmented_control(
            "谁来读私有的 radius",
            ["普通函数", "友元函数", "友元类 Drawer", "无关的类"],
            default="友元函数",
            required=True,
            wrap=True,
            key="cpp_data_friend",
        )
    allowed, reason = rules[(who, "读 radius")]
    if allowed:
        st.success(reason, title="可以读取")
    else:
        st.error(reason, title="编译器会拒绝")


def _show_const() -> None:
    rules = {
        ("常对象", "调用 radiusOf()"): (
            True,
            "`radiusOf` 末尾有 `const`，承诺不修改对象。常对象只能调用这样的成员函数。",
        ),
        ("常对象", "调用 setRadius()"): (
            False,
            "`setRadius` 会修改 `radius`。常对象上面不能调用它。",
        ),
        ("普通对象", "调用 radiusOf()"): (
            True,
            "普通对象可以调用 `const` 成员函数。`const` 限制的是函数里不修改对象，调用者可以是普通对象。",
        ),
        ("普通对象", "调用 setRadius()"): (
            True,
            "普通对象可以调用会修改数据的成员函数，`pool.setRadius(3)` 合法。",
        ),
        ("常引用", "调用 radiusOf()"): (
            True,
            "`const Circle&` 绑到对象上，不复制一份。通过它调用 `radiusOf` 只读取半径。",
        ),
        ("常引用", "调用 setRadius()"): (
            False,
            "常引用提供的是只读路径。`paint` 里写 `c.setRadius(1)` 会被拒绝，实参保持调用前的半径。",
        ),
    }
    with st.container(horizontal=True, vertical_alignment="bottom", gap="medium"):
        target = st.segmented_control(
            "通过什么使用对象",
            ["常对象", "普通对象", "常引用"],
            default="常对象",
            required=True,
            key="cpp_data_const_target",
        )
        action = st.segmented_control(
            "做哪一次调用",
            ["调用 radiusOf()", "调用 setRadius()"],
            default="调用 radiusOf()",
            required=True,
            key="cpp_data_const_action",
        )
    allowed, reason = rules[(target, action)]
    if allowed:
        st.success(reason, title="可以调用")
    else:
        st.error(reason, title="编译器会拒绝")


def _show_preprocess() -> None:
    steps = {
        "#include": (
            """
            // main.cpp 里写着
            #include "circle.h"

            // 预处理之后，这一行被换成 circle.h 的全部内容
            class Circle {
            public:
                Circle(float r);
            };
            """,
            "`#include` 在编译之前把指定文件的文本贴到这一行的位置。"
            "引号形式先到当前源文件所在目录找，尖括号形式到标准库目录找。",
        ),
        "#define": (
            """
            #define MAX(a, b) ((a) > (b) ? (a) : (b))

            int n = MAX(i++, j);
            // 预处理把这一行换成
            // int n = ((i++) > (j) ? (i++) : (j));
            """,
            "宏是文本替换，没有类型，也不遵守作用域。`MAX(i++, j)` 展开后，`i++` 出现两次。有类型的常量写成 `constexpr`，短计算写成内联函数或函数模板。",
        ),
        "头文件卫哨": (
            """
            #ifndef CIRCLE_H
            #define CIRCLE_H

            class Circle {
            public:
                Circle(float r);
            };

            #endif
            """,
            "同一个头文件被直接、间接包含两次时，类会被定义两次。第一次包含时 `CIRCLE_H` 还没有定义，预处理保留类定义，并定义这个宏。第二次再包含，`#ifndef` 失败，中间的内容被整段跳过。",
        ),
    }
    kind = st.segmented_control(
        "看哪一条预处理命令",
        list(steps),
        default="#include",
        required=True,
        key="cpp_data_pre",
    )
    code, text = steps[kind]
    st.code(code, language="c++")
    st.markdown(text)


def render() -> None:
    st.markdown(
        """
        一个名字能在多大范围内使用，一个对象从什么时候存在到什么时候消失，决定了数据能不能被多处共用，以及共用时会不会被改坏。
        这一章先看作用域和可见性，再看静态生存期与动态生存期，然后用静态成员和友元把共享写进类，用 `const` 保护共享的数据，最后把声明和定义分到多个文件里，看编译器真正拿到代码之前预处理做了什么。
        """
    )

    st.markdown("## 1. 标识符的作用域与可见性")
    st.markdown(
        """
        作用域是一个名字声明之后能够有效的那一段程序文本。同一个名字可以在不同作用域里各声明一次，它们是不同的实体。
        """
    )
    _show_scope()

    st.markdown("### 可见性")
    st.markdown(
        """
        可见性是在某一行写这个名字时，不加 `::`、对象名或类名，实际找到的是哪一个声明。内层的同名声明会把外层挡住。外层对象还在，只是这个位置的裸名字不再指向它。
        """
    )
    st.code(
        """
        int n = 1;

        void demo() {
            int n = 2;
            cout << n << endl;    // 2
            cout << ::n << endl;  // 1
        }
        """,
        language="c++",
    )
    _show_visibility()
    st.mermaid_chart(
        """
        flowchart TB
            Global["文件作用域 n = 1"]
            Local["demo 里的 n = 2"]
            UseN["写 n，看见 2"]
            UseGlobal["写 ::n，看见 1"]
            Global --> Local
            Local --> UseN
            Global --> UseGlobal
        """,
        alt="局部变量挡住全局变量，::n 仍能取到全局的 1",
    )

    st.markdown("## 2. 对象的生命期")
    st.markdown(
        """
        生命期是对象占用存储、构造函数已经执行、析构函数还没执行的那段时间。它和名字的作用域不是同一件事：作用域说的是源码里哪里能写这个名字，生命期说的是程序运行时对象活着多久。
        """
    )
    st.code(
        """
        int g = 1; // 静态生存期

        void f() {
            static int s = 0; // 静态生存期，只初始化一次
            int a = 0;        // 动态生存期，每次调用都是新对象
            ++s;
            ++a;
        }

        int main() {
            f();
            f();
            int* p = new int(7); // 自由存储，生命期由 delete 结束
            delete p;
            return 0;
        }
        """,
        language="c++",
    )
    _show_lifetime()
    static_life, dynamic_life, free_store = st.columns(3)
    with static_life:
        _part(
            "静态生存期",
            "全局变量、命名空间里的变量、静态局部变量、静态数据成员。它们的存储在程序整个运行期间都在。全局对象在 `main` 之前构造。",
        )
    with dynamic_life:
        _part(
            "动态生存期",
            "块里没有写 `static` 的局部对象，也叫自动对象。执行到声明时构造，离开这个块时按构造的相反顺序析构。",
        )
    with free_store:
        _part(
            "`new` 与 `delete`",
            "自由存储区里的对象从 `new` 构造，到对应的 `delete` 析构。它的生命期不跟着花括号走，由这两条语句决定。",
        )

    st.markdown("## 3. 类的静态成员")
    st.markdown("### 静态数据成员")
    st.markdown(
        """
        静态数据成员属于类，不属于某一个对象。所有对象看到的是同一份存储。类内用 `static` 声明，类外用 `类名::成员名` 定义并给初值。定义只写一次。
        """
    )
    st.code(
        """
        class Counter {
        public:
            Counter() { ++alive; }
            ~Counter() { --alive; }
            static int aliveCount() { return alive; }
        private:
            static int alive;
            int id;
        };

        int Counter::alive = 0; // 定义唯一的那一份

        Counter a;
        Counter b;
        int n = Counter::aliveCount(); // 2
        """,
        language="c++",
    )
    _show_static_members()
    st.markdown(
        "访问这份数据可以写 `Counter::aliveCount()`，也可以通过对象写 `a.aliveCount()`。两种写法用的都是类里那一份。C++17 还可以在类内写成 `inline static int alive = 0;`，那样就不必再在类外写定义。"
    )

    st.markdown("### 静态成员函数")
    st.markdown(
        """
        静态成员函数也用 `static` 声明，调用时可以不创建对象，直接写 `Counter::aliveCount()`。
        它没有 `this`。函数体里直接写的名字只能是静态成员、参数和局部变量。要使用某个对象自己的 `id`，就把这个对象通过参数传进来。
        """
    )
    no_this, with_object = st.columns(2)
    with no_this:
        _part(
            "可以直接写",
            "`return alive;` 用的是唯一那份静态数据。调用时可以一个对象都还没有，例如在创建对象之前查询 `Counter::aliveCount()`。",
        )
    with with_object:
        _part(
            "要通过参数才能碰到",
            "`id` 是每个对象自己的成员。静态函数没有“当前对象”，所以不能直接写 `id`。需要时写成 `aliveCount` 之外的普通成员函数，或者把对象传进静态函数。",
        )

    st.markdown("## 4. 类的友元")
    st.markdown("### 友元函数")
    st.markdown(
        """
        友元函数不是类的成员。它在类里用 `friend` 声明之后，可以访问这个类的私有成员和保护成员。
        声明写在类的哪个访问区都不改变这件事：友元不是成员，不受 `public` 或 `private` 对成员的那种划分。
        """
    )
    st.code(
        """
        class Circle {
            friend float readRadius(const Circle& c);
        public:
            Circle(float r) : radius(r) {}
        private:
            float radius;
        };

        float readRadius(const Circle& c) {
            return c.radius; // 友元可以读私有成员
        }
        """,
        language="c++",
    )

    st.markdown("### 友元类")
    st.markdown(
        """
        `friend class Drawer;` 表示 `Drawer` 的所有成员函数都是 `Circle` 的友元。
        友元关系单向授予：`Circle` 把权利给 `Drawer`，`Drawer` 并没有因此把权利交回 `Circle`。友元也不继承，`Drawer` 的派生类不会自动成为 `Circle` 的友元。
        """
    )
    st.code(
        """
        class Circle {
            friend class Drawer;
        public:
            Circle(float r) : radius(r) {}
        private:
            float radius;
        };

        class Drawer {
        public:
            float paint(const Circle& c) { return c.radius; }
        };
        """,
        language="c++",
    )
    _show_friend()

    st.markdown("## 5. 共享数据的保护")
    st.markdown(
        """
        数据被多处使用时，用 `const` 标明这条路径只读。常对象、常成员函数、常引用是三种不同的位置：对象本身、成员函数、绑到对象上的名字。
        """
    )
    st.markdown("### 常对象")
    st.markdown(
        """
        用 `const` 声明的对象，在构造完成之后不能再被修改。它只能调用带有 `const` 承诺的成员函数。
        """
    )

    st.markdown("### 用 const 修饰的类成员")
    const_fn, const_data = st.columns(2)
    with const_fn:
        _part(
            "常成员函数",
            "函数参数列表后面的 `const` 表示不修改这个对象的非 `mutable` 成员。常对象只能调用常成员函数。普通对象两种都可以调用。",
        )
    with const_data:
        _part(
            "常数据成员",
            "`const int id` 在对象的整个生命期里保持构造时的值。初值写在构造函数的初始化列表里，不能放进函数体里赋值。",
        )
    st.code(
        """
        class Circle {
        public:
            Circle(float r) : radius(r) {}
            float radiusOf() const { return radius; }
            void setRadius(float r) { radius = r; }
        private:
            float radius;
        };

        class Tag {
        public:
            Tag(int n) : id(n) {}
        private:
            const int id;
        };

        const Circle pool(10);
        float r = pool.radiusOf();
        """,
        language="c++",
    )

    st.markdown("### 常引用")
    st.markdown(
        """
        `const Circle&` 是对象的另一个名字，并且通过这个名字不能修改对象。函数参数写成常引用时，调用不会复制整个对象，函数体也不能改实参。
        常引用还可以绑到临时对象上，临时对象会活到这个引用的生命期结束；作为参数时，就是这一次函数调用期间。
        """
    )
    st.code(
        """
        void paint(const Circle& c) {
            float r = c.radiusOf();
        }

        Circle pool(10);
        paint(pool); // 不复制 pool，paint 里也不能改它的半径
        """,
        language="c++",
    )
    _show_const()

    st.markdown("## 6. 多文件结构和编译预处理命令")
    st.markdown("### 外部变量与外部函数")
    st.markdown(
        """
        一个程序可以分成多个源文件，分别编译，再链接成一个程序。名字要在文件之间共用，就需要外部链接：定义放在一个源文件里，其他文件只写声明。
        """
    )
    header_col, source_col = st.columns(2)
    with header_col:
        _part(
            "`circle.h` 里放声明",
            "类的定义、函数声明、`extern int circleCount;`。头文件可以被多个源文件包含。这里不定义 `circleCount`，避免每个包含它的文件都生成一份。",
        )
    with source_col:
        _part(
            "`circle.cpp` 里放定义",
            "`int circleCount = 0;` 和 `Circle::Circle(float r)` 的函数体只在这一个源文件里出现。链接时其他文件的声明会接到这一份定义上。",
        )
    st.code(
        """
        // circle.h
        #ifndef CIRCLE_H
        #define CIRCLE_H

        class Circle {
        public:
            Circle(float r);
            float radiusOf() const;
        private:
            float radius;
        };

        extern int circleCount;          // 声明：存储在别的文件里
        void logCircle(const Circle& c); // 函数声明，默认具有外部链接

        #endif
        """,
        language="c++",
    )
    st.code(
        """
        // circle.cpp
        #include "circle.h"

        int circleCount = 0; // 定义：真正分配存储的地方

        Circle::Circle(float r) : radius(r) {
            ++circleCount;
        }

        float Circle::radiusOf() const {
            return radius;
        }
        """,
        language="c++",
    )
    st.markdown(
        """
        变量的声明写成 `extern int circleCount;`，它不分配存储。定义写成 `int circleCount = 0;`，全程序只留一处。两个源文件都写下 `int circleCount = 0;` 时，链接会发现重复定义。

        函数声明默认就是外部的，所以头文件里的 `void logCircle(const Circle& c);` 不必再写 `extern`。定义放在一个 `.cpp` 里。写在文件作用域、并且加了 `static` 的函数或变量只在本文件内链接，其他文件看不见。
        """
    )

    st.markdown("### 标准 C++ 库")
    st.markdown(
        """
        标准库是语言标准规定的一套头文件和组件，放在命名空间 `std` 里。使用时包含对应头文件，名字前面写 `std::`。
        """
    )
    io_card, text_card, box_card = st.columns(3)
    with io_card:
        _part("`<iostream>`", "`std::cin`、`std::cout`、`std::endl`。`circle.cpp` 里的输入和输出就来自这里。")
    with text_card:
        _part("`<string>`", "`std::string` 保存一串字符，负责自己的内存。比手写字符数组更容易作为函数参数传来传去。")
    with box_card:
        _part("`<vector>`", "`std::vector<T>` 是可增长的数组。对象个数要到运行时才知道时，用它代替固定长度的数组。")
    st.code(
        """
        #include <iostream>
        #include <string>
        #include <vector>

        int main() {
            std::vector<std::string> names;
            names.push_back("pool");
            std::cout << names[0] << std::endl;
            return 0;
        }
        """,
        language="c++",
    )
    st.markdown(
        "头文件里避免写 `using namespace std;`。那个指令把 `std` 里的名字引进当前作用域，别的文件包含这个头文件时会把引进一并带上，增加同名冲突。"
    )

    st.markdown("### 编译预处理")
    st.markdown(
        """
        预处理发生在编译之前。它按 `#` 开头的命令改源文件文本，得到一个翻译单元，编译器再把翻译单元编成目标文件，链接器把多个目标文件和库合成可执行文件。
        """
    )
    st.mermaid_chart(
        """
        flowchart LR
            Src["circle.cpp 和 main.cpp"] --> Pre["预处理：展开 include、替换宏"]
            Pre --> Obj["分别编译成 .o"]
            Obj --> Link["链接：把 extern 声明接到唯一定义"]
            Link --> Exe["可执行文件"]
        """,
        alt="从源文件经过预处理、编译到链接的顺序",
    )
    _show_preprocess()
    include_card, define_card, guard_card = st.columns(3)
    with include_card:
        _part("`#include`", "把另一个文件的内容贴进来。自己的头文件用引号，标准库头文件用尖括号。")
    with define_card:
        _part("`#define`", "定义宏，后面的文本按这个规则替换。常量优先用 `constexpr`，它有类型，也遵守作用域。")
    with guard_card:
        _part("`#ifndef` / `#define` / `#endif`", "头文件卫哨。宏已经定义过时，跳过中间的内容，保证类和内联函数只被定义一次。")

    st.markdown(
        ''':red[missionary--2026.11.22]''',
        text_alignment="right",
    )
