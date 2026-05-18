package com.rpa.orchestrator;
import java.util.LinkedList;
import java.util.Queue;
public class QueueTask {
    // FIFO
    private Queue<String> queue = new LinkedList<>();
    // текст задач
    private String data;
    public QueueTask() {
    }
    public String getData() {
        return this.data;
    }
    // разрешает записывать текст
    public QueueTask(String data) {
        this.data = data;
    }
//    запуск
    public static void main(String[] args) {
    }
//    показывает нормальный текст а не адрес
    @Override
    public String toString() {
        return data;
    }
}