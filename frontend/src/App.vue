<template>
  <div id="app">
    <div v-if="!token">
      <h2>登录</h2>
      <input v-model="loginForm.username" placeholder="用户名">
      <input v-model="loginForm.password" placeholder="密码" type="password">
      <button @click="submitLogin">登录</button>
    </div>

    <div v-else>
      <h2>学生管理系统</h2>
      <button @click="activeTab='class'">班级管理</button>
      <button @click="activeTab='student'">学生管理</button>

      <!-- 班级 -->
      <div v-if="activeTab === 'class'">
        <h3>班级列表</h3>
        <input v-model="className" placeholder="班级名">
        <button @click="addClassFn">添加</button>
        <ul>
          <li v-for="item in classList" :key="item.id">
            {{ item.class_name }}
            <button @click="handleEditClass(item)">修改</button>
            <button @click="delClassFn(item.id)">删除</button>
          </li>
        </ul>
      </div>

      <!-- 学生 -->
      <div v-if="activeTab === 'student'">
        <h3>学生列表</h3>
        <input v-model="stuForm.name" placeholder="姓名">
        <input v-model="stuForm.age" placeholder="年龄">
        <select v-model="stuForm.clazz">
          <option v-for="c in classList" :value="c.id">{{ c.class_name }}</option>
        </select>
        <button @click="addStuFn">添加</button>
        <ul>
          <li v-for="item in stuList" :key="item.id">
            {{ item.name }} - {{ item.age }} - {{ item.class_name }}
            <button @click="handleEditStu(item)">修改</button>
            <button @click="delStuFn(item.id)">删除</button>
          </li>
        </ul>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { login, getClass, addClass, editClass, delClass, getStu, addStu, editStu, delStu } from './api'

const token = ref(localStorage.getItem('token') || '')
const activeTab = ref('class')
const loginForm = ref({ username: 'admin', password: '123456' })
const className = ref('')
const classList = ref([])
const stuForm = ref({ name: '', age: '', clazz: '' })
const stuList = ref([])

// 登录
const submitLogin = async () => {
  const res = await login(loginForm.value)
  if (res.data.code === 200) {
    localStorage.setItem('token', 'ok')
    token.value = 'ok'
    alert('登录成功')
    loadData()
  }else{
    alert('登录失败')
  }
}

// 加载数据
const loadData = async () => {
  const c = await getClass()
  classList.value = c.data.data
  const s = await getStu()
  stuList.value = s.data.data
}

// 班级操作
const addClassFn = async () => {
  await addClass({ class_name: className.value })
  className.value = ''
  loadData()
}
const handleEditClass = async (item) => {
  const name = prompt('输入新名称', item.class_name)
  if (name) {
    await editClass({ id: item.id, class_name: name })
    loadData()
  }
}
const delClassFn = async (id) => {
  await delClass(id)
  loadData()
}

// 学生操作
const addStuFn = async () => {
  await addStu(stuForm.value)
  stuForm.value = { name: '', age: '', clazz: '' }
  loadData()
}
const handleEditStu = async (item) => {
  const name = prompt('姓名', item.name)
  const age = prompt('年龄', item.age)
  await editStu({ id: item.id, name, age, clazz: item.clazz.id })
  loadData()
}
const delStuFn = async (id) => {
  await delStu(id)
  loadData()
}

onMounted(() => {
  if (token.value) loadData()
})
</script>