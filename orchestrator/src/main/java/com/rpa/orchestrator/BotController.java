package com.rpa.orchestrator;

import org.jspecify.annotations.NonNull;
import org.springframework.web.bind.annotation.*;
import java.util.Map;
import java.util.Queue;
import java.util.HashMap;
import java.util.concurrent.ConcurrentHashMap;

@RestController
@RequestMapping("/api")
public class BotController {
    private final Queue<QueueTask> queueTaskScrin = new java.util.concurrent.ConcurrentLinkedQueue<>();
    private final Queue<QueueTask> queueTaskTerminal = new java.util.concurrent.ConcurrentLinkedQueue<>();

    @PostMapping("/getTask")
    public Map<String, String> posttelo(@RequestBody @NonNull RobotRequest request) {
        Map<String, String> response = new HashMap<>();
        String robotId = request.getRobotId();
//        проверка ID робота
        if ("robot_agent".equals(robotId)) {
            QueueTask task = queueTaskTerminal.poll();
            if (task == null) {
                response.put("answer", "null");
            } else if (task.getData().startsWith("http")) {
                response.put("answer", task.getData());
            } else{
                response.put("answer", task.getData());
            }
        } else if ("robot_scrin".equals(robotId)) {
            QueueTask task = queueTaskScrin.poll();
            if (task == null) {
                response.put("answer", "null");
            } else {
                response.put("answer", task.getData());
            }
        } else {
            response.put("answer", "");
            response.put("taskId", "");
        }
        return response;
    }
    private final Map<String, Integer> status = new ConcurrentHashMap<>();
    @PostMapping("/MessageDS")
    public Map<String, String> checkStatus(@RequestBody BotController.RobotRequest request) {
    Map<String, String> response = new HashMap<>();
        String robotId = request.getRobotId();
        //        проверка ID робота
        if ("robot_ds".equals(robotId)) {
            response.put("answer", "сообщение было принято: статус"+ status);
            System.out.println(status);
        } else if ("robot_agent".equals(robotId)) {
            response.put("answer", "");
            status.put("terminalstat", 1);
            System.out.println(status);
        }
        return response;
    }
    private final Map<String, String> resulTerm = new ConcurrentHashMap<>();
    @PostMapping ("/resultTask")
    public Map<String, String> resultTask(@RequestBody BotController.RobotRequest request) {
        Map<String, String> response = new HashMap<>();
        String resultterm = request.resultterm;
        String robotId = request.robotId;
        System.out.println(resultterm);
        if ("robot_ds".equals(robotId)){
            response.put("answer", ""+resulTerm);
        } else if ("robot_agent".equals(robotId))  {
            resulTerm.put("result", resultterm);
            response.put("answer", "");
        }
        return response;
    }
    @PostMapping ("/postTask")
    public Map<String, String> postTask(@RequestBody BotController.RobotRequest request) {
        Map<String, String> response = new HashMap<>();
        String robotId = request.robotId;
        String command = request.command;
        //        проверка ID робота
        //        публикование задачи на queueTaskScrin так как эту очередь будет использовать scrin bot
        if ("robot_ds".equals(robotId)) {
            System.out.println("получен запрос от robot_ds");
            response.put("answer", "");
            if ((command.startsWith("scrin"))) {
                queueTaskScrin.add(new QueueTask(command));
            } else {
                queueTaskTerminal.add(new QueueTask(command));
            }
//            откладка
            System.out.println("команда:"+command);
            System.out.println("очередь queueTaskScrin:"+ queueTaskScrin);
            System.out.println("очередь queueTaskTerminal:"+ queueTaskTerminal);
        } else {
            response.put("answer", "я вас незнаю");
        }

        return response;
    }
    static class RobotRequest {
        private String command;
        private String resultterm;
        private int terminalstat = 0;
        private String getResultterm(){
            return resultterm;
        }
        public int getstatterm(){
            return terminalstat;
        }
        public String getCommand(){
            return command;
        }
        private String robotId;
        public String getRobotId() {
            return robotId;
        }
        public void setResultterm(String resultterm){
            this.resultterm = resultterm;
        }
        public void setRobotId(String robotId) {
            this.robotId = robotId;
        }
        public void setTerminalstat(int terminalstat) {
            this.terminalstat = terminalstat;
        }
    }
}
